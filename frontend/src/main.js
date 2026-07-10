import { createApp } from "vue"
import App from "./App.vue"
import router from "./router"
import axios from "axios"
import "bootstrap/dist/css/bootstrap.min.css"
import "bootstrap/dist/js/bootstrap.bundle.min.js"
import "./style.css"

// Restore token from sessionStorage on app load
const token = sessionStorage.getItem("auth_token")
if (token) {
    axios.defaults.headers.common["Authentication-Token"] = token
    axios.defaults.headers.common["Authentication"] = token
}

// Intercept responses (specifically login) to capture token
axios.interceptors.response.use(
    (response) => {
        if (response.data && response.data.auth_token) {
            const auth_token = response.data.auth_token
            sessionStorage.setItem("auth_token", auth_token)
            axios.defaults.headers.common["Authentication-Token"] = auth_token
            axios.defaults.headers.common["Authentication"] = auth_token
        }
        return response
    },
    (error) => {
        return Promise.reject(error)
    }
);

// Cleanup token and headers on logout (sessionStorage remove or clear)
const originalRemoveItem = sessionStorage.removeItem
sessionStorage.removeItem = function(key) {
    if (key === "role" || key === "user_id" || key === "name" || key === "auth_token") {
        originalRemoveItem.call(sessionStorage, "auth_token")
        delete axios.defaults.headers.common["Authentication-Token"]
        delete axios.defaults.headers.common["Authentication"]
    }
    return originalRemoveItem.apply(this, arguments)
}

const originalClear = sessionStorage.clear
sessionStorage.clear = function() {
    delete axios.defaults.headers.common["Authentication-Token"]
    delete axios.defaults.headers.common["Authentication"]
    return originalClear.apply(this, arguments)
}

createApp(App).use(router).mount("#app")