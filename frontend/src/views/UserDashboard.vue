<script setup>

import Navbar from "../components/Navbar.vue"
import { ref, onMounted } from "vue"
import axios from "axios"

const treks = ref([])

// Load all open treks
async function loadTreks() {

    try {

        const response = await axios.get(
            "http://127.0.0.1:5000/user/treks"
        )

        treks.value = response.data

    }

    catch (error) {

        console.log(error)

    }

}

// Book Trek
async function bookTrek(trekId) {
    const userId = Number(sessionStorage.getItem("user_id") || 0)
    if (!userId) {
        alert("Please log in first")
        return
    }

    try {
        const response = await axios.post(
            "http://127.0.0.1:5000/user/book",
            {
                user_id: userId,
                trek_id: trekId
            }
        )

        alert(response.data.message)
        loadTreks()

    } catch (error) {
        console.log(error)
        if (error.response) {
            alert(error.response.data.message)
        }
    }
}

onMounted(() => {

    loadTreks()

})

</script>

<template>

<Navbar />

<div class="container my-4">

    <!-- Header Section -->
    <div class="mb-4">
        <h2 class="fw-bold">User Dashboard</h2>
        <p class="text-secondary">Explore open treks and register for your next adventure.</p>
        <hr />
    </div>

    <!-- Treks Grid -->
    <div class="row">

        <div v-if="!treks.length" class="col-12 text-center my-4">
            <div class="card p-4 shadow-sm mx-auto" style="max-width: 500px;">
                <h5 class="text-secondary mb-2">No Open Treks Available</h5>
                <p class="text-muted">Check back later for new upcoming trekking schedules.</p>
            </div>
        </div>

        <div
            class="col-md-4 col-sm-6 mb-4"
            v-for="trek in treks"
            :key="trek.id"
        >

            <div class="card h-100 shadow-sm">
                <!-- Simple Header -->
                <div class="card-header bg-success text-white">
                    <h5 class="mb-0 fw-bold">{{ trek.name }}</h5>
                </div>

                <div class="card-body d-flex flex-column">
                    <p class="mb-2"><strong>Location:</strong> {{ trek.location }}</p>
                    <p class="mb-2">
                        <strong>Difficulty:</strong> 
                        <span class="badge bg-secondary">{{ trek.difficulty }}</span>
                    </p>
                    <p class="mb-2"><strong>Duration:</strong> {{ trek.duration }} Days</p>
                    <p class="mb-2"><strong>Price:</strong> ₹{{ trek.price }}</p>
                    <p class="mb-3"><strong>Slots Available:</strong> {{ trek.available_slots }}</p>
                    <p class="text-muted small mb-3">{{ trek.description || 'No description provided.' }}</p>

                    <div class="mt-auto pt-2 border-top">
                        <button
                            class="btn btn-success w-100"
                            @click="bookTrek(trek.id)"
                        >
                            Book Trek
                        </button>
                    </div>
                </div>

            </div>

        </div>

    </div>

</div>

</template>