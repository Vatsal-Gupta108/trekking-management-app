import { createRouter, createWebHistory } from "vue-router"

import LoginView from "../views/LoginView.vue"
import RegisterView from "../views/RegisterView.vue"
import AdminDashboard from "../views/AdminDashboard.vue"
import StaffDashboard from "../views/StaffDashboard.vue"
import UserDashboard from "../views/UserDashboard.vue"
import ManageTreks from "../views/ManageTreks.vue"
import AddTrek from "../views/AddTrek.vue"
import EditTrek from "../views/EditTrek.vue"
import BookingHistory from "../views/BookingHistory.vue"
import ProfileView from "../views/ProfileView.vue"
import SearchView from "../views/SearchView.vue"
import BookingView from "../views/BookingView.vue"
import ReportsView from "../views/ReportsView.vue"
import NotificationView from "../views/NotificationsView.vue"

const routes = [

    {
        path: "/",
        redirect: "/login"
    },

    {
        path: "/login",
        component: LoginView
    },

    {
        path: "/register",
        component: RegisterView
    },

    {
        path: "/admin",
        component: AdminDashboard,
        meta: {
            role: "Admin"
        }
    },

    {
        path: "/staff",
        component: StaffDashboard,
        meta: {
            role: "Staff"
        }
    },

    {
        path: "/user",
        component: UserDashboard,
        meta: {
            role: "User"
        }
    },

    {
        path: "/manage-treks",
        component: ManageTreks,
        meta: {
            role: "Admin"
        }
    },

    {
        path: "/add-trek",
        component: AddTrek,
        meta: {
            role: "Admin"
        }
    },

    {
        path: "/edit-trek",
        component: EditTrek,
        meta: {
            role: "Admin"
        }
    },

    {
        path: "/booking-history",
        component: BookingHistory,
        meta: {
            role: "User"
        }
    },

    {
        path: "/profile",
        component: ProfileView
    },

    {
        path: "/search",
        component: SearchView
    },

    {
        path: "/booking",
        component: BookingView,
        meta: {
            role: "User"
        }
    },

    {
        path: "/reports",
        component: ReportsView,
        meta: {
            role: "Admin"
        }
    },

    {
        path: "/notifications",
        component: NotificationView
    }

]

const router = createRouter({

    history: createWebHistory(),

    routes

})

// Route Guard
router.beforeEach((to, from, next) => {

    const role = sessionStorage.getItem("role")

    // Public pages
    if (
        to.path === "/login" ||
        to.path === "/register"
    ) {

        if (role) {

            // Redirect logged-in users to their dashboard
            if (role === "Admin") {

                next("/admin")

            } else if (role === "Staff") {

                next("/staff")

            } else {

                next("/user")

            }

            return

        }

        next()
        return

    }

    // User not logged in
    if (!role) {

        next("/login")
        return

    }

    // Check role
    if (to.meta.role && to.meta.role !== role) {

        alert("Access Denied")

        next("/login")

        return

    }

    next()

})

export default router