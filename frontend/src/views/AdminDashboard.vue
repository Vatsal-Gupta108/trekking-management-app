<script setup>

import Navbar from "../components/Navbar.vue"
import { ref, onMounted } from "vue"
import { useRouter } from "vue-router"
import axios from "axios"

const router = useRouter()

// Store dashboard data
const dashboard = ref({
    total_users: 0,
    total_staff: 0,
    total_treks: 0,
    total_bookings: 0
})

const activeTab = ref("none")
const users = ref([])
const staff = ref([])
const bookings = ref([])

const newStaffName = ref("")
const newStaffEmail = ref("")
const newStaffPhone = ref("")
const newStaffPassword = ref("")

// Get dashboard data from backend
async function loadDashboard() {

    try {

        const response = await axios.get(
            "http://127.0.0.1:5000/admin/dashboard"
        )

        dashboard.value = response.data

    }

    catch (error) {

        console.log(error)

    }

}

async function selectTab(tab) {
    if (activeTab.value === tab) {
        activeTab.value = "none"
        return
    }
    activeTab.value = tab
    if (tab === "users") {
        loadUsers()
    } else if (tab === "staff") {
        loadStaff()
    } else if (tab === "bookings") {
        loadBookings()
    }
}

async function loadUsers() {
    try {
        const response = await axios.get("http://127.0.0.1:5000/admin/users")
        users.value = response.data
    } catch (error) {
        console.error("Error loading users:", error)
    }
}

async function toggleUserActive(userId) {
    try {
        const response = await axios.put(`http://127.0.0.1:5000/admin/users/${userId}/toggle`)
        alert(response.data.message)
        loadUsers()
        loadDashboard()
    } catch (error) {
        console.error("Error toggling user status:", error)
    }
}

async function loadStaff() {
    try {
        const response = await axios.get("http://127.0.0.1:5000/admin/staff")
        staff.value = response.data
    } catch (error) {
        console.error("Error loading staff:", error)
    }
}

async function toggleStaffActive(staffId) {
    try {
        const response = await axios.put(`http://127.0.0.1:5000/admin/staff/${staffId}/toggle`)
        alert(response.data.message)
        loadStaff()
        loadDashboard()
    } catch (error) {
        console.error("Error toggling staff status:", error)
    }
}

async function addStaff() {
    try {
        const response = await axios.post("http://127.0.0.1:5000/admin/staff", {
            name: newStaffName.value,
            email: newStaffEmail.value,
            phone: newStaffPhone.value,
            password: newStaffPassword.value
        })
        alert(response.data.message)
        newStaffName.value = ""
        newStaffEmail.value = ""
        newStaffPhone.value = ""
        newStaffPassword.value = ""
        loadStaff()
        loadDashboard()
    } catch (error) {
        if (error.response) {
            alert(error.response.data.message)
        } else {
            alert("Error adding staff")
        }
    }
}

async function loadBookings() {
    try {
        const response = await axios.get("http://127.0.0.1:5000/admin/bookings")
        bookings.value = response.data
    } catch (error) {
        console.error("Error loading bookings:", error)
    }
}

async function exportAllBookings() {
    const adminId = Number(sessionStorage.getItem("user_id") || 0)
    try {
        const response = await axios.get(`http://127.0.0.1:5000/admin/export/bookings/${adminId}`)
        alert(response.data.message)
    } catch (error) {
        console.error("Admin export failed:", error)
        alert("Failed to start admin export")
    }
}

// Automatically run when page opens
onMounted(() => {

    loadDashboard()

})

</script>

<template>

<Navbar />

<div class="container my-5">

    <!-- Header Section -->
    <div class="mb-5">
        <h1 class="h2 text-dark mb-1 fw-bold">Admin Dashboard</h1>
        <p class="text-secondary">Overview of system statistics, treks, user profiles, staff assignments, and bookings.</p>
    </div>

    <!-- Statistics Cards -->
    <div class="row mb-5">

        <div class="col-md-3 col-sm-6 mb-4">
            <div class="card text-center border-0 shadow-sm bg-success bg-opacity-10 h-100">
                <div class="card-body py-4">
                    <span class="text-success fw-bold text-uppercase small tracking-wider">Total Users</span>
                    <h2 class="display-6 fw-bold mt-2 text-success mb-0">
                        {{ dashboard.total_users }}
                    </h2>
                </div>
            </div>
        </div>

        <div class="col-md-3 col-sm-6 mb-4">
            <div class="card text-center border-0 shadow-sm bg-success bg-opacity-10 h-100">
                <div class="card-body py-4">
                    <span class="text-success fw-bold text-uppercase small tracking-wider">Total Staff</span>
                    <h2 class="display-6 fw-bold mt-2 text-success mb-0">
                        {{ dashboard.total_staff }}
                    </h2>
                </div>
            </div>
        </div>

        <div class="col-md-3 col-sm-6 mb-4">
            <div class="card text-center border-0 shadow-sm bg-success bg-opacity-10 h-100">
                <div class="card-body py-4">
                    <span class="text-success fw-bold text-uppercase small tracking-wider">Total Treks</span>
                    <h2 class="display-6 fw-bold mt-2 text-success mb-0">
                        {{ dashboard.total_treks }}
                    </h2>
                </div>
            </div>
        </div>

        <div class="col-md-3 col-sm-6 mb-4">
            <div class="card text-center border-0 shadow-sm bg-success bg-opacity-10 h-100">
                <div class="card-body py-4">
                    <span class="text-success fw-bold text-uppercase small tracking-wider">Total Bookings</span>
                    <h2 class="display-6 fw-bold mt-2 text-success mb-0">
                        {{ dashboard.total_bookings }}
                    </h2>
                </div>
            </div>
        </div>

    </div>

    <!-- Action Bar & Tabs Toggle -->
    <div class="card border-0 shadow-sm p-4 mb-5">
        <h5 class="fw-bold mb-3 text-dark">Quick Operations</h5>
        <div class="d-flex flex-wrap gap-2">
            <button
                class="btn btn-success shadow-sm"
                @click="router.push('/add-trek')"
            >
                Add Trek
            </button>

            <button
                class="btn btn-primary shadow-sm"
                @click="router.push('/manage-treks')"
            >
                Manage Treks
            </button>

            <button 
                class="btn btn-warning text-dark fw-bold shadow-sm"
                @click="selectTab('users')"
            >
                {{ activeTab === 'users' ? 'Hide Users' : 'Manage Users' }}
            </button>

            <button 
                class="btn btn-secondary shadow-sm"
                @click="selectTab('staff')"
            >
                {{ activeTab === 'staff' ? 'Hide Staff' : 'Manage Staff' }}
            </button>

            <button 
                class="btn btn-dark shadow-sm"
                @click="selectTab('bookings')"
            >
                {{ activeTab === 'bookings' ? 'Hide Bookings' : 'View Bookings' }}
            </button>

            <button
                class="btn btn-info text-dark fw-bold shadow-sm"
                @click="exportAllBookings"
            >
                Export All Bookings (CSV)
            </button>
        </div>
    </div>

    <!-- Bookings Tab Content -->
    <div v-if="activeTab === 'bookings'" class="card border-0 shadow-sm p-4 mb-5">
        <div class="border-bottom pb-3 mb-4 d-flex justify-content-between align-items-center flex-wrap gap-2">
            <h4 class="fw-bold text-dark mb-0">User Bookings list</h4>
            <div class="d-flex align-items-center gap-2">
                <button class="btn btn-sm btn-success shadow-sm" @click="exportAllBookings" :disabled="!bookings.length">Export Bookings (CSV)</button>
                <span class="badge bg-success bg-opacity-10 text-success">{{ bookings.length }} Bookings</span>
            </div>
        </div>
        <div v-if="!bookings.length" class="text-muted text-center py-4">No bookings found in the system.</div>
        <div v-else class="table-responsive">
            <table class="table table-hover align-middle">
                <thead class="table-light">
                    <tr>
                        <th class="border-0">ID</th>
                        <th class="border-0">User Name</th>
                        <th class="border-0">Trek Name</th>
                        <th class="border-0">Booking Date</th>
                        <th class="border-0">Status</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="b in bookings" :key="b.id">
                        <td><strong>#{{ b.id }}</strong></td>
                        <td>{{ b.user_name }}</td>
                        <td>{{ b.trek_name }}</td>
                        <td><small class="text-muted">{{ b.booking_date }}</small></td>
                        <td>
                            <span class="badge" :class="{
                                'bg-success': b.status === 'Booked',
                                'bg-danger': b.status === 'Cancelled',
                                'bg-secondary': b.status === 'Completed'
                            }">{{ b.status }}</span>
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>

    <!-- Users Tab Content -->
    <div v-if="activeTab === 'users'" class="card border-0 shadow-sm p-4 mb-5">
        <div class="border-bottom pb-3 mb-4 d-flex justify-content-between align-items-center">
            <h4 class="fw-bold text-dark mb-0">Registered Trekkers</h4>
            <span class="badge bg-success bg-opacity-10 text-success">{{ users.length }} Users</span>
        </div>
        <div v-if="!users.length" class="text-muted text-center py-4">No registered users found.</div>
        <div v-else class="table-responsive">
            <table class="table table-hover align-middle">
                <thead class="table-light">
                    <tr>
                        <th class="border-0">ID</th>
                        <th class="border-0">Name</th>
                        <th class="border-0">Email</th>
                        <th class="border-0">Phone</th>
                        <th class="border-0">Status</th>
                        <th class="border-0 text-end">Action</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="u in users" :key="u.id">
                        <td><strong>#{{ u.id }}</strong></td>
                        <td class="fw-semibold">{{ u.name }}</td>
                        <td>{{ u.email }}</td>
                        <td>{{ u.phone || 'N/A' }}</td>
                        <td>
                            <span class="badge" :class="u.active ? 'bg-success' : 'bg-danger'">
                                {{ u.active ? 'Active' : 'Deactivated' }}
                            </span>
                        </td>
                        <td class="text-end">
                            <button 
                                class="btn btn-sm shadow-sm" 
                                :class="u.active ? 'btn-outline-danger' : 'btn-success'"
                                @click="toggleUserActive(u.id)"
                            >
                                {{ u.active ? 'Deactivate' : 'Activate' }}
                            </button>
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>

    <!-- Staff Tab Content -->
    <div v-if="activeTab === 'staff'" class="card border-0 shadow-sm p-4 mb-5">
        <div class="border-bottom pb-3 mb-4 d-flex justify-content-between align-items-center">
            <h4 class="fw-bold text-dark mb-0">Trek Staff Management</h4>
            <span class="badge bg-success bg-opacity-10 text-success">{{ staff.length }} Profiles</span>
        </div>
        
        <!-- Add Staff Form -->
        <div class="row mb-5">
            <div class="col-lg-6">
                <div class="card border-0 shadow-sm bg-light p-4">
                    <h5 class="fw-bold text-dark mb-3">Add New Staff Member</h5>
                    <div class="mb-3">
                        <label class="form-label small fw-bold text-secondary">Full Name</label>
                        <input class="form-control" placeholder="Name" v-model="newStaffName" />
                    </div>
                    <div class="mb-3">
                        <label class="form-label small fw-bold text-secondary">Email Address</label>
                        <input class="form-control" type="email" placeholder="email@example.com" v-model="newStaffEmail" />
                    </div>
                    <div class="mb-3">
                        <label class="form-label small fw-bold text-secondary">Contact Phone</label>
                        <input class="form-control" placeholder="Phone" v-model="newStaffPhone" />
                    </div>
                    <div class="mb-4">
                        <label class="form-label small fw-bold text-secondary">Login Password</label>
                        <input class="form-control" type="password" placeholder="Password" v-model="newStaffPassword" />
                    </div>
                    <button class="btn btn-success w-100 shadow-sm" @click="addStaff">Create Staff Account</button>
                </div>
            </div>
        </div>

        <div v-if="!staff.length" class="text-muted text-center py-4">No trek staff profiles created.</div>
        <div v-else class="table-responsive">
            <table class="table table-hover align-middle">
                <thead class="table-light">
                    <tr>
                        <th class="border-0">Staff ID</th>
                        <th class="border-0">Name</th>
                        <th class="border-0">Email</th>
                        <th class="border-0">Phone</th>
                        <th class="border-0">Status</th>
                        <th class="border-0 text-end">Action</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="s in staff" :key="s.id">
                        <td><strong>#{{ s.id }}</strong></td>
                        <td class="fw-semibold">{{ s.name }}</td>
                        <td>{{ s.email }}</td>
                        <td>{{ s.phone || 'N/A' }}</td>
                        <td>
                            <span class="badge" :class="s.status === 'Active' ? 'bg-success' : 'bg-danger'">
                                {{ s.status }}
                            </span>
                        </td>
                        <td class="text-end">
                            <button 
                                class="btn btn-sm shadow-sm" 
                                :class="s.status === 'Active' ? 'btn-outline-danger' : 'btn-success'"
                                @click="toggleStaffActive(s.id)"
                            >
                                {{ s.status === 'Active' ? 'Deactivate' : 'Activate' }}
                            </button>
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>

</div>

</template>