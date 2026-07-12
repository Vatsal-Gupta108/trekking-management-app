<script setup>

import Navbar from "../components/Navbar.vue"
import { ref, onMounted } from "vue"
import axios from "axios"

const bookings = ref([])

// Logged in user
const userId = Number(sessionStorage.getItem("user_id") || 0)

async function exportCSV() {
    try {
        const response = await axios.get(`http://127.0.0.1:5000/user/export/${userId}`)
        alert(response.data.message)
    } catch (error) {
        console.error("Export failed:", error)
        alert("Failed to start export")
    }
}

// Load booking history
async function loadBookings() {

    try {

        const response = await axios.get(
            `http://127.0.0.1:5000/user/history/${userId}`
        )

        bookings.value = response.data

    }

    catch (error) {

        console.log(error)

    }

}

onMounted(() => {

    loadBookings()

})

</script>

<template>

<Navbar />

<div class="container my-4">

    <!-- Header Section -->
    <div class="d-flex justify-content-between align-items-center mb-4 flex-wrap gap-2">
        <div>
            <h2 class="fw-bold">Booking History</h2>
            <p class="text-secondary mb-0">Review all your previous and active trek reservations.</p>
        </div>
        <button
            class="btn btn-success"
            @click="exportCSV"
            :disabled="!bookings.length"
        >
            Export History (CSV)
        </button>
    </div>
    <hr />

    <!-- Bookings Table Card -->
    <div class="card p-3 shadow-sm">
        <div v-if="!bookings.length" class="text-center py-4 text-muted">
            <h5>No Booking History Found</h5>
            <p class="mb-0">You haven't reserved any treks yet. Explore treks to make your first booking!</p>
        </div>
        <div v-else class="table-responsive">
            <table class="table table-bordered table-striped align-middle mb-0">
                <thead>
                    <tr>
                        <th>Booking ID</th>
                        <th>Trek Route</th>
                        <th>Location</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="booking in bookings" :key="booking.booking_id">
                        <td>#{{ booking.booking_id }}</td>
                        <td><strong>{{ booking.trek }}</strong></td>
                        <td>{{ booking.location }}</td>
                        <td>
                            <span class="badge" :class="{
                                'bg-success': booking.status === 'Booked',
                                'bg-danger': booking.status === 'Cancelled',
                                'bg-secondary': booking.status === 'Completed'
                            }">{{ booking.status }}</span>
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>

</div>

</template>