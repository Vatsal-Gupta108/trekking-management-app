<script setup>

import { ref } from "vue"
import { useRouter } from "vue-router"
import axios from "axios"

const router = useRouter()

const email = ref("")
const password = ref("")

async function login() {

    try {

        const response = await axios.post(
            "http://127.0.0.1:5000/login",
            {
                email: email.value,
                password: password.value
            }
        )

        // Save user details
        sessionStorage.setItem(
            "user_id",
            response.data.user_id
        )

        sessionStorage.setItem(
            "name",
            response.data.name
        )

        sessionStorage.setItem(
            "role",
            response.data.role
        )

        alert(response.data.message)

        // Redirect according to role
        if (response.data.role == "Admin") {

            router.push("/admin")

        }

        else if (response.data.role == "Staff") {

            router.push("/staff")

        }

        else {

            router.push("/user")

        }

    }

    catch (error) {

        console.log(error)

        if (error.response) {

            alert(error.response.data.message)

        }

        else {

            alert("Server Error")

        }

    }

}

</script>

<template>

<div class="container my-4">

    <div class="row justify-content-center py-4">
        <div class="col-md-5">
            <div class="text-center mb-4">
                <h2 class="fw-bold text-success">Trekking Management</h2>
                <p class="text-secondary">Sign in to manage and book your trekking adventures</p>
                <hr />
            </div>
            
            <div class="card p-3 shadow-sm">
                <h4 class="fw-bold text-dark mb-3 text-center">Trek Login</h4>

                <div class="mb-3">
                    <label class="form-label fw-bold text-secondary">Email Address</label>
                    <input
                        class="form-control"
                        type="email"
                        placeholder="name@example.com"
                        v-model="email"
                    >
                </div>

                <div class="mb-3">
                    <label class="form-label fw-bold text-secondary">Password</label>
                    <input
                        class="form-control"
                        type="password"
                        placeholder="••••••••"
                        v-model="password"
                    >
                </div>

                <button
                    class="btn btn-success w-100"
                    @click="login"
                >
                    Login
                </button>

                <div class="text-center mt-3">
                    <span class="text-muted">Don't have an account? </span>
                    <router-link to="/register" class="text-success fw-bold text-decoration-none">Register here</router-link>
                </div>
            </div>
        </div>
    </div>

</div>

</template>