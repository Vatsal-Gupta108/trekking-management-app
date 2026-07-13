<script setup>

import { ref, onMounted } from "vue"
import { useRouter } from "vue-router"
import axios from "axios"
import Navbar from "../components/Navbar.vue"

const router = useRouter()

function editTrek(id) {
    router.push(`/edit-trek?id=${id}`)
}

const treks = ref([])

// Load all treks
async function loadTreks() {

    try {

        const response = await axios.get(
            "http://127.0.0.1:5000/admin/treks"
        )

        treks.value = response.data

    }

    catch (error) {

        console.log(error)

    }

}

// Delete trek
async function deleteTrek(id) {

    if (!confirm("Delete this trek?")) {
        return
    }

    try {

        await axios.delete(
            `http://127.0.0.1:5000/admin/treks/${id}`
        )

        alert("Trek Deleted Successfully")

        loadTreks()

    }

    catch (error) {

        console.log(error)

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
    <div class="d-flex justify-content-between align-items-center mb-4 flex-wrap gap-2">
        <div>
            <h2 class="fw-bold">Manage Trekking Routes</h2>
            <p class="text-secondary mb-0">Monitor open status, available slots, and details of all system routes.</p>
        </div>
        <button
            class="btn btn-success"
            @click="router.push('/add-trek')"
        >
            Add New Trek
        </button>
    </div>
    <hr />

    <!-- Treks Table Card -->
    <div class="card p-3 shadow-sm">
        <div v-if="!treks.length" class="text-center py-4 text-muted">
            <h5>No Trekking Routes Found</h5>
            <p class="mb-0">Get started by creating your very first trekking route!</p>
        </div>
        <div v-else class="table-responsive">
            <table class="table table-bordered table-striped align-middle mb-0">
                <thead>
                    <tr>
                        <th>Trek ID</th>
                        <th>Trek Name</th>
                        <th>Location</th>
                        <th>Difficulty</th>
                        <th>Slots Available</th>
                        <th>Status</th>
                        <th class="text-end">Actions</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="trek in treks" :key="trek.id">
                        <td>#{{ trek.id }}</td>
                        <td><strong>{{ trek.name }}</strong></td>
                        <td>{{ trek.location }}</td>
                        <td>
                            <span class="badge bg-secondary">{{ trek.difficulty }}</span>
                        </td>
                        <td>{{ trek.available_slots }}</td>
                        <td>
                            <span class="badge bg-secondary">{{ trek.status }}</span>
                        </td>
                        <td class="text-end">
                            <button
                                class="btn btn-sm btn-primary me-2"
                                @click="editTrek(trek.id)"
                            >
                                Edit
                            </button>
                            <button
                                class="btn btn-sm btn-danger"
                                @click="deleteTrek(trek.id)"
                            >
                                Delete
                            </button>
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>

</div>

</template>