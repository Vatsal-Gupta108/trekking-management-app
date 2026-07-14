<script setup>

import Navbar from "../components/Navbar.vue"
import { onMounted } from "vue"
import axios from "axios"
import Chart from "chart.js/auto"

async function loadChartData() {
    try {
        const response = await axios.get("http://127.0.0.1:5000/admin/treks")
        const treks = response.data

        let easyCount = 0
        let moderateCount = 0
        let hardCount = 0

        treks.forEach(trek => {
            if (trek.difficulty === "Easy") {
                easyCount++
            } else if (trek.difficulty === "Moderate") {
                moderateCount++
            } else if (trek.difficulty === "Hard") {
                hardCount++
            }
        })

        new Chart(document.getElementById("trekChart"), {

            type: "bar",

            data: {

                labels: [
                    "Easy",
                    "Moderate",
                    "Hard"
                ],

                datasets: [

                    {
                        label: "Number of Treks",

                        data: [easyCount, moderateCount, hardCount],
                        backgroundColor: ["#198754", "#ffc107", "#dc3545"],
                        borderRadius: 6

                    }

                ]

            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        ticks: {
                            precision: 0
                        }
                    }
                }
            }

        })
    } catch (error) {
        console.error("Error loading chart data:", error)
    }
}

onMounted(() => {
    loadChartData()
})

</script>

<template>

<Navbar />

<div class="container my-4">

    <!-- Header Section -->
    <div class="mb-4">
        <h2 class="fw-bold">Analytics & Reports</h2>
        <p class="text-secondary">Visual analysis of trekking routes by difficulty level.</p>
        <hr />
    </div>

    <!-- Chart Card -->
    <div class="row justify-content-center">
        <div class="col-md-8 col-lg-7">
            <div class="card shadow-sm p-3">
                <h5 class="fw-bold mb-3 text-center">Trek Difficulty Distribution</h5>
                <div style="position: relative; height: 350px; width: 100%;">
                    <canvas id="trekChart"></canvas>
                </div>
            </div>
        </div>
    </div>

</div>

</template>