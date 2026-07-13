<script setup>

import Navbar from "../components/Navbar.vue"
import { ref, onMounted } from "vue"
import axios from "axios"

const assignedTreks = ref([])
const selectedTrek = ref(null)
const participants = ref([])
const editSlots = ref(0)
const editStatus = ref("Open")

const userId = Number(sessionStorage.getItem("user_id") || 0)

// Load assigned treks
async function loadAssignedTreks() {
    try {
        const response = await axios.get(`http://127.0.0.1:5000/staff/${userId}/treks`)
        assignedTreks.value = response.data
    } catch (error) {
        console.error("Error loading assigned treks:", error)
    }
}

// Select a trek to view participants and edit settings
async function selectTrek(trek) {
    selectedTrek.value = trek
    editSlots.value = trek.available_slots
    editStatus.value = trek.status
    
    // Load participants
    try {
        const response = await axios.get(`http://127.0.0.1:5000/staff/participants/${trek.id}`)
        participants.value = response.data
    } catch (error) {
        console.error("Error loading participants:", error)
        participants.value = []
    }
}

// Update slots and status
async function updateTrek() {
    if (!selectedTrek.value) return

    try {
        const response = await axios.put(
            `http://127.0.0.1:5000/staff/trek/${selectedTrek.value.id}`,
            {
                user_id: userId,
                available_slots: Number(editSlots.value),
                status: editStatus.value
            }
        )

        alert(response.data.message)
        
        // Refresh treks and update selected trek ref
        await loadAssignedTreks()
        const updated = assignedTreks.value.find(t => t.id === selectedTrek.value.id)
        if (updated) {
            selectedTrek.value = updated
        } else {
            selectedTrek.value = null
        }

    } catch (error) {
        console.log(error)
        if (error.response) {
            alert(error.response.data.message)
        }
    }
}

async function exportParticipants() {
    if (!selectedTrek.value) return
    try {
        const response = await axios.get(`http://127.0.0.1:5000/staff/export/participants/${selectedTrek.value.id}/${userId}`)
        alert(response.data.message)
    } catch (error) {
        console.error("Staff export failed:", error)
        alert("Failed to start staff export")
    }
}

async function exportParticipantsDirect(trek) {
    try {
        const response = await axios.get(`http://127.0.0.1:5000/staff/export/participants/${trek.id}/${userId}`)
        alert(response.data.message)
    } catch (error) {
        console.error("Staff export failed:", error)
        alert("Failed to start staff export")
    }
}

onMounted(() => {
    loadAssignedTreks()
})

</script>

<template>

<Navbar />

<div class="container my-5">

    <!-- Header Section -->
    <div class="mb-5">
        <h1 class="h2 text-dark mb-1 fw-bold">Staff Dashboard</h1>
        <p class="text-secondary">Manage slots, track participant rosters, and coordinate your assigned trekking routes.</p>
    </div>

    <div class="row">
        <!-- Assigned Treks Card -->
        <div class="col-12 mb-5">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-success text-white">
                    <h5 class="mb-0 fw-bold">Assigned Treks</h5>
                </div>
                <div class="card-body p-4">
                    <div v-if="!assignedTreks.length" class="text-center py-4 text-muted">
                        No treks currently assigned to you.
                    </div>
                    <div v-else class="table-responsive">
                        <table class="table table-hover align-middle mb-0">
                            <thead class="table-light">
                                <tr>
                                    <th class="border-0">Trek ID</th>
                                    <th class="border-0">Name</th>
                                    <th class="border-0">Location</th>
                                    <th class="border-0">Slots Available</th>
                                    <th class="border-0">Status</th>
                                    <th class="border-0">Participants</th>
                                    <th class="border-0 text-end">Action</th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr v-for="trek in assignedTreks" :key="trek.id">
                                    <td><strong>#{{ trek.id }}</strong></td>
                                    <td class="fw-semibold">{{ trek.name }}</td>
                                    <td>{{ trek.location }}</td>
                                    <td>{{ trek.available_slots }}</td>
                                    <td>
                                        <span class="badge" :class="{
                                            'bg-success': trek.status === 'Open',
                                            'bg-danger': trek.status === 'Closed',
                                            'bg-warning text-dark': trek.status === 'Pending',
                                            'bg-info text-dark': trek.status === 'Started',
                                            'bg-secondary': trek.status === 'Completed'
                                        }">{{ trek.status }}</span>
                                    </td>
                                    <td>
                                        <span class="badge bg-light text-dark border">{{ trek.participants }} registered</span>
                                    </td>
                                    <td class="text-end">
                                        <div class="d-inline-flex gap-2">
                                            <button 
                                                class="btn btn-sm btn-primary shadow-sm"
                                                @click="selectTrek(trek)"
                                            >
                                                Manage
                                            </button>
                                            <button 
                                                class="btn btn-sm btn-success shadow-sm"
                                                @click="exportParticipantsDirect(trek)"
                                                :disabled="trek.participants === 0"
                                            >
                                                Export CSV
                                            </button>
                                        </div>
                                    </td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </div>
            </div>
        </div>

        <!-- Management Pane (Visible when a trek is selected) -->
        <div class="col-12" v-if="selectedTrek">
            <div class="row">
                <!-- Update Slots & Status -->
                <div class="col-md-6 mb-4">
                    <div class="card border-0 shadow-sm h-100">
                        <div class="card-header bg-primary text-white">
                            <h5 class="mb-0 fw-bold">Update Slots & Status</h5>
                        </div>
                        <div class="card-body p-4">
                            <h6 class="fw-bold mb-4 text-muted">Trek Name: {{ selectedTrek.name }}</h6>
                            <div class="mb-3">
                                <label class="form-label fw-semibold text-secondary">Available Slots</label>
                                <input 
                                    type="number" 
                                    class="form-control" 
                                    v-model="editSlots"
                                />
                            </div>
                            <div class="mb-4">
                                <label class="form-label fw-semibold text-secondary">Trek Status</label>
                                <select class="form-select" v-model="editStatus">
                                    <option>Pending</option>
                                    <option>Open</option>
                                    <option>Closed</option>
                                    <option>Started</option>
                                    <option>Completed</option>
                                </select>
                            </div>
                            <button class="btn btn-success w-100 shadow-sm" @click="updateTrek">
                                Save Changes
                            </button>
                        </div>
                    </div>
                </div>

                <!-- Participants List -->
                <div class="col-md-6 mb-4">
                    <div class="card border-0 shadow-sm h-100">
                        <div class="card-header bg-dark text-white d-flex justify-content-between align-items-center flex-wrap gap-2">
                            <h5 class="mb-0 fw-bold">Registered Participants</h5>
                            <button class="btn btn-sm btn-outline-light shadow-sm" @click="exportParticipants" :disabled="!participants.length">Export List (CSV)</button>
                        </div>
                        <div class="card-body p-4">
                            <div v-if="!participants.length" class="text-center py-4 text-muted">
                                No participants booked for this trek yet.
                            </div>
                            <div v-else class="table-responsive">
                                <table class="table table-hover align-middle mb-0">
                                    <thead class="table-light">
                                        <tr>
                                            <th class="border-0">Booking ID</th>
                                            <th class="border-0">User Name</th>
                                            <th class="border-0">Status</th>
                                        </tr>
                                    </thead>
                                    <tbody>
                                        <tr v-for="part in participants" :key="part.booking_id">
                                            <td><strong>#{{ part.booking_id }}</strong></td>
                                            <td class="fw-semibold">{{ part.user_name }}</td>
                                            <td>
                                                <span class="badge bg-light text-dark border">{{ part.booking_status }}</span>
                                            </td>
                                        </tr>
                                    </tbody>
                                </table>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

</div>

</template>