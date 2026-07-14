<script setup>

import Navbar from "../components/Navbar.vue"
import { ref, onMounted } from "vue"
import axios from "axios"

const notifications = ref([])
const userId = Number(sessionStorage.getItem("user_id") || 0)

// Load notifications
async function loadNotifications() {

    try {

        const response = await axios.get(
            `http://127.0.0.1:5000/user/notifications/${userId}`
        )

        notifications.value = response.data

    }

    catch (error) {

        console.log(error)

    }

}

onMounted(() => {

    loadNotifications()

})

</script>

<template>

<Navbar />

<div class="container my-4">

    <!-- Header Section -->
    <div class="mb-4">
        <h2 class="fw-bold">Notifications</h2>
        <p class="text-secondary">Stay updated with registration reminders and CSV export links.</p>
        <hr />
    </div>

    <!-- Notifications List -->
    <div v-if="!notifications.length" class="text-center py-4">
        <div class="card p-4 shadow-sm mx-auto" style="max-width: 500px;">
            <h5 class="text-secondary mb-2">No Notifications</h5>
            <p class="text-muted mb-0">You are all caught up! New notifications will appear here.</p>
        </div>
    </div>

    <div v-else class="row justify-content-center">
        <div class="col-lg-8">
            <div
                class="card shadow-sm mb-3"
                v-for="notification in notifications"
                :key="notification.id"
            >
                <div class="card-header bg-light d-flex justify-content-between align-items-center">
                    <h6 class="fw-bold text-dark mb-0">Alert #{{ notification.id }}</h6>
                    <small class="text-muted">{{ notification.created_at }}</small>
                </div>
                <div class="card-body">
                    <p class="card-text text-secondary mb-0">
                        {{ notification.message }}
                    </p>
                </div>
            </div>
        </div>
    </div>

</div>

</template>