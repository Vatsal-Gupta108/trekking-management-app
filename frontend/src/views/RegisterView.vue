<script setup>
import { ref } from "vue"
import axios from "axios"

const name = ref("")
const email = ref("")
const phone = ref("")
const password = ref("")

async function register() {

    try {

        const response = await axios.post("http://127.0.0.1:5000/register", {
            name: name.value,
            email: email.value,
            phone: phone.value,
            password: password.value
        })

        alert(response.data.message)

        name.value = ""
        email.value = ""
        phone.value = ""
        password.value = ""

    } catch (error){

    console.log(error)

    if (error.response) {
        alert(error.response.data.message)
    } else {
        alert(error.message)
    }
}

}
</script>

<template>

<div class="container my-4">

    <div class="row justify-content-center py-4">
        <div class="col-md-6 col-lg-5">
            <div class="text-center mb-4">
                <h2 class="fw-bold text-success">Create Account</h2>
                <p class="text-secondary">Join us and start booking your trekking journeys</p>
                <hr />
            </div>
            
            <div class="card p-3 shadow-sm">
                <h4 class="fw-bold text-dark mb-3 text-center">User Registration</h4>

                <div class="mb-3">
                    <label class="form-label fw-bold text-secondary">Full Name</label>
                    <input
                        class="form-control"
                        type="text"
                        placeholder="John Doe"
                        v-model="name"
                    >
                </div>

                <div class="mb-3">
                    <label class="form-label fw-bold text-secondary">Email Address</label>
                    <input
                        class="form-control"
                        type="email"
                        placeholder="john@example.com"
                        v-model="email"
                    >
                </div>

                <div class="mb-3">
                    <label class="form-label fw-bold text-secondary">Phone Number</label>
                    <input
                        class="form-control"
                        type="text"
                        placeholder="10-digit number"
                        v-model="phone"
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
                    @click="register"
                >
                    Register
                </button>

                <div class="text-center mt-3">
                    <span class="text-muted">Already have an account? </span>
                    <router-link to="/login" class="text-success fw-bold text-decoration-none">Login here</router-link>
                </div>
            </div>
        </div>
    </div>

</div>

</template>