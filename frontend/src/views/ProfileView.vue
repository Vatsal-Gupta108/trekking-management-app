<script setup>

import Navbar from "../components/Navbar.vue"
import { ref, onMounted } from "vue"
import axios from "axios"

const userId = Number(sessionStorage.getItem("user_id") || 0)

const name = ref("")
const email = ref("")
const phone = ref("")

// Load profile
async function loadProfile() {

    try {

        const response = await axios.get(
            `http://127.0.0.1:5000/user/profile/${userId}`
        )

        name.value = response.data.name
        email.value = response.data.email
        phone.value = response.data.phone

    }

    catch (error) {

        console.log(error)

    }

}

// Update profile
async function updateProfile() {

    try {

        const response = await axios.put(
            `http://127.0.0.1:5000/user/profile/${userId}`,
            {
                name: name.value,
                email: email.value,
                phone: phone.value
            }
        )

        alert(response.data.message)

    }

    catch (error) {

        console.log(error)

    }

}

onMounted(() => {

    loadProfile()

})

</script>

<template>

<Navbar />

<div class="container my-4">

    <div class="row justify-content-center">
        <div class="col-md-6 col-lg-5">
            
            <!-- Page Header -->
            <div class="mb-4 text-center">
                <h2 class="fw-bold">My Profile</h2>
                <p class="text-secondary">Keep your contact and profile details up to date.</p>
                <hr />
            </div>

            <!-- Profile Form Card -->
            <div class="card p-3 shadow-sm">
                
                <div class="mb-3">
                    <label class="form-label fw-bold text-secondary">Full Name</label>
                    <input
                        class="form-control"
                        placeholder="Name"
                        v-model="name"
                    >
                </div>

                <div class="mb-3">
                    <label class="form-label fw-bold text-secondary">Email Address</label>
                    <input
                        class="form-control"
                        placeholder="Email"
                        v-model="email"
                    >
                </div>

                <div class="mb-3">
                    <label class="form-label fw-bold text-secondary">Phone Number</label>
                    <input
                        class="form-control"
                        placeholder="Phone"
                        v-model="phone"
                    >
                </div>

                <button
                    class="btn btn-success w-100"
                    @click="updateProfile"
                >
                    Save Profile Changes
                </button>

            </div>

        </div>
    </div>

</div>

</template>