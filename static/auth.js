import Keycloak from "https://cdn.jsdelivr.net/npm/keycloak-js@26.2.5/lib/keycloak.js";

const sendBtn = document.getElementById("sendBtn");
sendBtn.disabled = true; // khóa nút cho đến khi đăng nhập xong

let keycloak;

// script.js gọi hàm này thay cho fetch
window.authFetch = async (url, options = {}) => {
    if (!keycloak?.authenticated) {
        throw new Error("Bạn chưa đăng nhập.");
    }
    try {
        await keycloak.updateToken(30); // làm mới token nếu sắp hết hạn
    } catch {
        await keycloak.login();
        throw new Error("Phiên đăng nhập đã hết hạn.");
    }
    return fetch(url, {
        ...options,
        headers: { ...options.headers, Authorization: `Bearer ${keycloak.token}` },
    });
};

try {
    const config = await (await fetch("/api/config")).json();
    keycloak = new Keycloak(config);
    await keycloak.init({
        onLoad: "login-required",
        pkceMethod: "S256",
        checkLoginIframe: false,
    });

    document.getElementById("userName").textContent =
        keycloak.tokenParsed.preferred_username;
    sendBtn.disabled = false;

    document.getElementById("logoutBtn").onclick = () => {
        localStorage.removeItem("travel_thread_id");
        keycloak.logout({ redirectUri: `${location.origin}/` });
    };
} catch (error) {
    console.error(error);
    showError("Không kết nối được Keycloak.");
}