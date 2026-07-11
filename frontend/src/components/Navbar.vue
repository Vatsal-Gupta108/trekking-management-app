<script setup>

import { RouterLink, useRouter } from "vue-router"

const router = useRouter()

const role = sessionStorage.getItem("role")
const isLoggedIn = !!role

// Logout user
function logout() {

    sessionStorage.removeItem("user_id")
    sessionStorage.removeItem("name")
    sessionStorage.removeItem("role")

    alert("Logout Successful")

    router.push("/login")

}

</script>

<template>

<nav class="navbar navbar-expand-lg navbar-dark bg-success shadow-sm sticky-top" style="padding: 12px 0;">

    <div class="container">

        <!-- Project Logo -->
        <RouterLink class="navbar-brand d-flex align-items-center" to="/">
            <span class="fs-4 fw-bold text-white">Trekking Management</span>
        </RouterLink>

        <!-- Mobile Toggle Button -->
        <button
            class="navbar-toggler border-0"
            type="button"
            data-bs-toggle="collapse"
            data-bs-target="#navbar"
        >
            <span class="navbar-toggler-icon"></span>
        </button>

        <div class="collapse navbar-collapse" id="navbar">

            <ul class="navbar-nav ms-auto align-items-center">

                <li class="nav-item px-1" v-if="role === 'Admin'">
                    <RouterLink class="nav-link fw-semibold" to="/admin">
                        Admin Dashboard
                    </RouterLink>
                </li>

                <li class="nav-item px-1" v-if="role === 'Staff'">
                    <RouterLink class="nav-link fw-semibold" to="/staff">
                        Staff Dashboard
                    </RouterLink>
                </li>

                <li class="nav-item px-1" v-if="role === 'User'">
                    <RouterLink class="nav-link fw-semibold" to="/user">
                        User Dashboard
                    </RouterLink>
                </li>

                <li class="nav-item px-1" v-if="!isLoggedIn">
                    <RouterLink class="nav-link fw-semibold" to="/login">
                        Login
                    </RouterLink>
                </li>

                <li class="nav-item px-1" v-if="role === 'Admin'">
                    <RouterLink class="nav-link fw-semibold" to="/manage-treks">
                        Manage Treks
                    </RouterLink>
                </li>

                <li class="nav-item px-1" v-if="role === 'User'">
                    <RouterLink class="nav-link fw-semibold" to="/booking-history">
                        Booking History
                    </RouterLink>
                </li>

                <li class="nav-item px-1" v-if="isLoggedIn">
                    <RouterLink class="nav-link fw-semibold" to="/profile">
                        Profile
                    </RouterLink>
                </li>

                <li class="nav-item px-1" v-if="role === 'User'">
                    <RouterLink class="nav-link fw-semibold" to="/booking">
                        Book Trek
                    </RouterLink>
                </li>

                <li class="nav-item px-1" v-if="isLoggedIn">
                    <RouterLink class="nav-link fw-semibold" to="/search">
                        Search
                    </RouterLink>
                </li>

                <li class="nav-item px-1" v-if="role === 'Admin'">
                    <RouterLink class="nav-link fw-semibold" to="/reports">
                        Reports
                    </RouterLink>
                </li>

                <li class="nav-item px-1" v-if="isLoggedIn">
                    <RouterLink class="nav-link fw-semibold" to="/notifications">
                        Notifications
                    </RouterLink>
                </li>

                <li class="nav-item px-1" v-if="!isLoggedIn">
                    <RouterLink class="nav-link fw-semibold" to="/register">
                        Register
                    </RouterLink>
                </li>

                <!-- Logout Button -->
                <li class="nav-item ms-2" v-if="isLoggedIn">
                    <button
                        class="btn btn-danger btn-sm shadow-sm"
                        @click="logout"
                    >
                        Logout
                    </button>
                </li>

            </ul>

        </div>

    </div>

</nav>

</template>