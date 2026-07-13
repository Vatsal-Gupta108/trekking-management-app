<script setup>

import Navbar from "../components/Navbar.vue"
import { ref, onMounted } from "vue"
import { useRouter } from "vue-router"
import axios from "axios"

const router = useRouter()

// Form variables
const name = ref("")
const location = ref("")
const difficulty = ref("")
const duration = ref("")
const price = ref("")
const available_slots = ref("")
const description = ref("")
const status = ref("Open")

const staffList = ref([])
const staff_id = ref("")

// Load active staff members
async function loadStaff() {
    try {
        const response = await axios.get("http://127.0.0.1:5000/admin/staff")
        staffList.value = response.data.filter(s => s.status === "Active")
    } catch (error) {
        console.error("Error loading staff:", error)
    }
}

// Add new trek
async function addTrek() {

    try {

        const response = await axios.post(
            "http://127.0.0.1:5000/admin/treks",
            {
                name: name.value,
                location: location.value,
                difficulty: difficulty.value,
                duration: Number(duration.value),
                price: Number(price.value),
                available_slots: Number(available_slots.value),
                description: description.value,
                status: status.value,
                staff_id: staff_id.value ? Number(staff_id.value) : null
            }
        )

        alert(response.data.message)

        // Clear form
        name.value = ""
        location.value = ""
        difficulty.value = ""
        duration.value = ""
        price.value = ""
        available_slots.value = ""
        description.value = ""
        status.value = "Open"
        staff_id.value = ""

        router.push("/manage-treks")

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

onMounted(() => {
    loadStaff()
})

</script>

<template>

<Navbar />

<div class="container my-4">

    <div class="row justify-content-center">
        <div class="col-lg-8 col-md-10">
            
            <!-- Page Header -->
            <div class="mb-4 text-center">
                <h2 class="fw-bold">Add New Trekking Route</h2>
                <p class="text-secondary">Register a new trek route, set slot constraints, and assign staff members.</p>
                <hr />
            </div>

            <!-- Form Card -->
            <div class="card p-3 shadow-sm">
                
                <div class="row">
                    <div class="col-md-6 mb-3">
                        <label class="form-label fw-bold text-secondary">Trek Name</label>
                        <input
                            class="form-control"
                            placeholder="e.g. Valley of Flowers"
                            v-model="name"
                        >
                    </div>

                    <div class="col-md-6 mb-3">
                        <label class="form-label fw-bold text-secondary">Location</label>
                        <input
                            class="form-control"
                            placeholder="e.g. Uttarakhand"
                            v-model="location"
                        >
                    </div>
                </div>

                <div class="row">
                    <div class="col-md-6 mb-3">
                        <label class="form-label fw-bold text-secondary">Difficulty Level</label>
                        <select
                            class="form-select"
                            v-model="difficulty"
                        >
                            <option value="">Select Difficulty</option>
                            <option>Easy</option>
                            <option>Moderate</option>
                            <option>Hard</option>
                        </select>
                    </div>

                    <div class="col-md-6 mb-3">
                        <label class="form-label fw-bold text-secondary">Duration (Days)</label>
                        <input
                            class="form-control"
                            type="number"
                            placeholder="e.g. 6"
                            v-model="duration"
                        >
                    </div>
                </div>

                <div class="row">
                    <div class="col-md-6 mb-3">
                        <label class="form-label fw-bold text-secondary">Price (INR)</label>
                        <input
                            class="form-control"
                            type="number"
                            placeholder="e.g. 9500"
                            v-model="price"
                        >
                    </div>

                    <div class="col-md-6 mb-3">
                        <label class="form-label fw-bold text-secondary">Available Slots</label>
                        <input
                            class="form-control"
                            type="number"
                            placeholder="e.g. 15"
                            v-model="available_slots"
                        >
                    </div>
                </div>

                <div class="row">
                    <div class="col-md-6 mb-3">
                        <label class="form-label fw-bold text-secondary">Assign Trek Staff</label>
                        <select
                            class="form-select"
                            v-model="staff_id"
                        >
                            <option value="">Assign Trek Staff (Optional)</option>
                            <option v-for="staff in staffList" :key="staff.id" :value="staff.id">
                                {{ staff.name }}
                            </option>
                        </select>
                    </div>

                    <div class="col-md-6 mb-3">
                        <label class="form-label fw-bold text-secondary">Initial Status</label>
                        <select
                            class="form-select"
                            v-model="status"
                        >
                            <option>Open</option>
                            <option>Closed</option>
                        </select>
                    </div>
                </div>

                <div class="mb-3">
                    <label class="form-label fw-bold text-secondary">Description</label>
                    <textarea
                        class="form-control"
                        rows="4"
                        placeholder="Detailed instructions or route description..."
                        v-model="description"
                    ></textarea>
                </div>

                <div class="d-flex gap-2 justify-content-end">
                    <button
                        class="btn btn-secondary"
                        @click="router.push('/manage-treks')"
                    >
                        Cancel
                    </button>
                    <button
                        class="btn btn-success px-4"
                        @click="addTrek"
                    >
                        Add Trek
                    </button>
                </div>

            </div>

        </div>
    </div>

</div>

</template>