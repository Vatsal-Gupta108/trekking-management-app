<script setup>
import Navbar from "../components/Navbar.vue"
import { ref } from "vue"
import axios from "axios"

const location = ref("")
const difficulty = ref("")
const treks = ref([])

const userRole = ref(sessionStorage.getItem("role") || "User")
const searchType = ref("treks")
const searchQuery = ref("")
const users = ref([])
const staff = ref([])

async function performSearch() {
    if (searchType.value === "treks") {
        try {
            const response = await axios.get(
                "http://127.0.0.1:5000/search",
                {
                    params: {
                        location: location.value,
                        difficulty: difficulty.value
                    }
                }
            )
            treks.value = response.data
        } catch (error) {
            console.log(error)
        }
    } else {
        try {
            const response = await axios.get(
                "http://127.0.0.1:5000/admin/search",
                {
                    params: {
                        type: searchType.value,
                        query: searchQuery.value
                    }
                }
            )
            if (searchType.value === "users") {
                users.value = response.data
            } else {
                staff.value = response.data
            }
        } catch (error) {
            console.log(error)
        }
    }
}

function changeSearchType(type) {
    searchType.value = type
    treks.value = []
    users.value = []
    staff.value = []
}
</script>

<template>
<Navbar />

<div class="container my-4">
    <h2>Search Page</h2>
    <hr />

    <!-- Admin Switcher -->
    <div v-if="userRole === 'Admin'" class="mb-3">
        <button class="btn btn-primary me-2" @click="changeSearchType('treks')">Search Treks</button>
        <button class="btn btn-primary me-2" @click="changeSearchType('users')">Search Users</button>
        <button class="btn btn-primary" @click="changeSearchType('staff')">Search Staff</button>
    </div>

    <!-- Search Form for Treks -->
    <div v-if="searchType === 'treks'" class="mb-4">
        <h4>Search Treks</h4>
        <div class="row">
            <div class="col-md-4 mb-2">
                <input type="text" class="form-control" placeholder="Location" v-model="location" />
            </div>
            <div class="col-md-4 mb-2">
                <select class="form-select" v-model="difficulty">
                    <option value="">Select Difficulty</option>
                    <option value="Easy">Easy</option>
                    <option value="Moderate">Moderate</option>
                    <option value="Hard">Hard</option>
                </select>
            </div>
            <div class="col-md-4">
                <button class="btn btn-success w-100" @click="performSearch">Search</button>
            </div>
        </div>
    </div>

    <!-- Search Form for Users/Staff -->
    <div v-else class="mb-4">
        <h4>Search {{ searchType === 'users' ? 'Users' : 'Staff' }}</h4>
        <div class="row">
            <div class="col-md-8 mb-2">
                <input type="text" class="form-control" placeholder="Search by name or email" v-model="searchQuery" />
            </div>
            <div class="col-md-4">
                <button class="btn btn-success w-100" @click="performSearch">Search</button>
            </div>
        </div>
    </div>

    <!-- Results Section -->
    <div class="mt-4">
        <h3>Search Results</h3>
        
        <!-- Trek Results Table -->
        <div v-if="searchType === 'treks'">
            <div v-if="!treks.length" class="alert alert-info">No treks found.</div>
            <table v-else class="table table-bordered table-striped">
                <thead>
                    <tr>
                        <th>Trek Name</th>
                        <th>Location</th>
                        <th>Difficulty</th>
                        <th>Duration (Days)</th>
                        <th>Price</th>
                        <th>Available Slots</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="trek in treks" :key="trek.id">
                        <td>{{ trek.name }}</td>
                        <td>{{ trek.location }}</td>
                        <td>{{ trek.difficulty }}</td>
                        <td>{{ trek.duration }}</td>
                        <td>{{ trek.price }}</td>
                        <td>{{ trek.available_slots }}</td>
                        <td>{{ trek.status }}</td>
                    </tr>
                </tbody>
            </table>
        </div>

        <!-- User Results Table -->
        <div v-if="searchType === 'users'">
            <div v-if="!users.length" class="alert alert-info">No users found.</div>
            <table v-else class="table table-bordered table-striped">
                <thead>
                    <tr>
                        <th>User ID</th>
                        <th>Name</th>
                        <th>Email</th>
                        <th>Phone</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="u in users" :key="u.id">
                        <td>{{ u.id }}</td>
                        <td>{{ u.name }}</td>
                        <td>{{ u.email }}</td>
                        <td>{{ u.phone || 'N/A' }}</td>
                        <td>{{ u.active ? 'Active' : 'Deactivated' }}</td>
                    </tr>
                </tbody>
            </table>
        </div>

        <!-- Staff Results Table -->
        <div v-if="searchType === 'staff'">
            <div v-if="!staff.length" class="alert alert-info">No staff members found.</div>
            <table v-else class="table table-bordered table-striped">
                <thead>
                    <tr>
                        <th>Staff ID</th>
                        <th>Name</th>
                        <th>Email</th>
                        <th>Phone</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="s in staff" :key="s.id">
                        <td>{{ s.id }}</td>
                        <td>{{ s.name }}</td>
                        <td>{{ s.email }}</td>
                        <td>{{ s.phone || 'N/A' }}</td>
                        <td>{{ s.status }}</td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
</div>
</template>