const apiBaseUrl = window.location.origin;

const usernameInput = document.getElementById("username");
const passwordInput = document.getElementById("password");
const loginBtn = document.getElementById("login-btn");
const loginStatus = document.getElementById("login-status");

async function doLogin() {
    const username = usernameInput.value.trim();
    const password = passwordInput.value.trim();

    if (!username || !password) {
        loginStatus.textContent = "Enter username and password.";
        return;
    }

    loginStatus.textContent = "Logging in...";
    loginBtn.disabled = true;

    try {
        const response = await fetch(`${apiBaseUrl}/login`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ username, password })
        });

        if (!response.ok) {
            loginStatus.textContent = "Server error.";
            return;
        }

        const data = await response.json();
        if (!data.success) {
            loginStatus.textContent = data.message || "Invalid credentials.";
            return;
        }

        // Simple client-side flag; not secure but fine for demo.
        localStorage.setItem("tts_logged_in", "1");
        window.location.href = "/app";
    } catch (e) {
        loginStatus.textContent = "Request failed.";
    } finally {
        loginBtn.disabled = false;
    }
}

loginBtn.addEventListener("click", doLogin);

passwordInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter") {
        doLogin();
    }
});
