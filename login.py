
import streamlit as st


def login_screen(authenticate, register):

    left, center, right = st.columns([1, 1.15, 1])

    with center:

        st.markdown("""
        <div class="login-heading">
            <div class="login-logo">🛡️</div>
            <div class="login-brand">TrustLLM</div>
            <div class="login-subtitle">
                INTELLIGENT AI RELIABILITY PLATFORM
            </div>
            <div class="login-description">
                Hallucination Detection & Reliability Assessment
            </div>
        </div>
        """, unsafe_allow_html=True)

        login_tab, register_tab = st.tabs(
            ["Sign In", "Create Account"]
        )

        with login_tab:

            st.markdown("### Welcome Back")
            st.caption("Sign in to access your research workspace.")

            with st.form("login_form"):

                username = st.text_input(
                    "Username",
                    placeholder="Enter your username"
                )

                password = st.text_input(
                    "Password",
                    type="password",
                    placeholder="Enter your password"
                )

                submitted = st.form_submit_button(
                    "Sign In  →",
                    use_container_width=True
                )

            if submitted:

                if not username.strip() or not password:
                    st.warning("Please enter username and password.")

                else:
                    user_id = authenticate(username, password)

                    if user_id:
                        st.session_state.user_id = user_id
                        st.session_state.username = username.strip()
                        st.rerun()

                    else:
                        st.error("Invalid username or password.")

        with register_tab:

            st.markdown("### Create Your Account")
            st.caption("Register to start using TrustLLM.")

            with st.form("register_form"):

                new_user = st.text_input(
                    "Username",
                    placeholder="Choose username"
                )

                new_pass = st.text_input(
                    "Password",
                    type="password",
                    placeholder="Minimum 8 characters"
                )

                confirm = st.text_input(
                    "Confirm Password",
                    type="password",
                    placeholder="Re-enter password"
                )

                submitted = st.form_submit_button(
                    "Create Account  →",
                    use_container_width=True
                )

            if submitted:

                if len(new_user.strip()) < 3:
                    st.error("Username must contain at least 3 characters.")

                elif len(new_pass) < 8:
                    st.error("Password must contain at least 8 characters.")

                elif new_pass != confirm:
                    st.error("Passwords do not match.")

                else:
                    ok, message = register(new_user, new_pass)

                    if ok:
                        st.success(message)
                    else:
                        st.error(message)

        st.markdown("""
        <div class="login-footer">
            ✦ Secure AI Research Environment
            <br><br>
            TrustLLM · NLP Research Framework
        </div>
        """, unsafe_allow_html=True)
