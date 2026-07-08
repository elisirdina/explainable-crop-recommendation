import streamlit as st

from db import get_supabase_client


def initialize_auth_state():
    """
    Initialize login-related Streamlit session state.
    """

    default_values = {
        "authenticated": False,
        "user_id": None,
        "user_email": None,
        "full_name": None,
        "access_token": None,
        "refresh_token": None,
    }

    for key, value in default_values.items():
        if key not in st.session_state:
            st.session_state[key] = value


def login_user(email, password):
    """
    Login existing user using Supabase Auth.
    """

    supabase = get_supabase_client()

    response = supabase.auth.sign_in_with_password(
        {
            "email": email,
            "password": password,
        }
    )

    if response.user and response.session:
        user_metadata = response.user.user_metadata or {}

        st.session_state.authenticated = True
        st.session_state.user_id = response.user.id
        st.session_state.user_email = response.user.email
        st.session_state.full_name = user_metadata.get("full_name", "")
        st.session_state.access_token = response.session.access_token
        st.session_state.refresh_token = response.session.refresh_token
        return True

    return False


def register_user(email, password, full_name):
    """
    Register new user using Supabase Auth.
    """

    supabase = get_supabase_client()

    response = supabase.auth.sign_up(
        {
            "email": email,
            "password": password,
            "options": {
                "data": {
                    "full_name": full_name,
                }
            },
        }
    )

    return response

def load_user_profile():
    """
    Load the profile of the currently logged-in user.
    """

    if not st.session_state.get("authenticated"):
        return None

    supabase = get_authenticated_supabase_client()

    response = (
        supabase
        .table("profiles")
        .select("id, full_name, email, created_at")
        .eq("id", st.session_state.user_id)
        .single()
        .execute()
    )

    return response.data
    

def logout_user():
    """
    Clear current login session.
    """

    st.session_state.authenticated = False
    st.session_state.user_id = None
    st.session_state.user_email = None
    st.session_state.full_name = None
    st.session_state.access_token = None
    st.session_state.refresh_token = None

    st.rerun()


def show_logged_in_sidebar():
    """
    Show logged-in user account information.
    """

    if st.session_state.get("authenticated"):
        full_name = st.session_state.get("full_name") or "Registered user"
        user_email = st.session_state.get("user_email") or ""

        st.sidebar.markdown(
            f"""
            <div class="sidebar-section">
                <div class="sidebar-section-title">👤 ACCOUNT</div>
                <div class="sidebar-text">
                    Logged in as:<br>
                    <b>{full_name}</b><br>
                    {user_email}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if st.sidebar.button("Logout", use_container_width=True):
            logout_user()

def show_auth_page():
    """
    Display login/register page.
    Return True only if user is logged in.
    """

    initialize_auth_state()

    if st.session_state.authenticated:
        return True

    st.title("🌾 Explainable Crop Recommendation System")
    st.caption("Please login or register to use the crop recommendation prototype.")

    with st.container(border=True):
        st.markdown("### 🔐 User Access")

        login_tab, register_tab = st.tabs(["Login", "Register"])

        with login_tab:
            with st.form("login_form"):
                email = st.text_input("Email", key="login_email")
                password = st.text_input(
                    "Password",
                    type="password",
                    key="login_password",
                )

                login_button = st.form_submit_button(
                    "Login",
                    use_container_width=True,
                )

            if login_button:
                if not email or not password:
                    st.error("Please enter both email and password.")
                else:
                    try:
                        success = login_user(email, password)

                        if success:
                            st.success("Login successful.")
                            st.rerun()
                        else:
                            st.error("Login failed. Please check your email and password.")

                    except Exception as error:
                        st.error("Login failed. Please check your email and password.")
                        st.caption(str(error))

        with register_tab:
            with st.form("register_form"):
                full_name = st.text_input("Full name", key="register_full_name")
                new_email = st.text_input("Email", key="register_email")
                new_password = st.text_input(
                    "Password",
                    type="password",
                    key="register_password",
                )
                confirm_password = st.text_input(
                    "Confirm password",
                    type="password",
                    key="confirm_password",
                )

                register_button = st.form_submit_button(
                    "Register",
                    use_container_width=True,
                )

            if register_button:
                if not full_name or not new_email or not new_password or not confirm_password:
                    st.error("Please complete all registration fields.")

                elif new_password != confirm_password:
                    st.error("Passwords do not match.")

                elif len(new_password) < 6:
                    st.error("Password must contain at least 6 characters.")

                else:
                    try:
                        response = register_user(
                            email=new_email,
                            password=new_password,
                            full_name=full_name,
                        )

                        if response.user:
                            st.success(
                                "Registration successful. You may now login. "
                                "If email confirmation is enabled, please confirm your email first."
                            )
                        else:
                            st.error("Registration failed. Please try again.")

                    except Exception as error:
                        st.error("Registration failed.")
                        st.caption(str(error))

    return False
