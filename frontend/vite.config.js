import path from "node:path"
import vue from "@vitejs/plugin-vue"
import frappeui from "frappe-ui/vite"
import Icons from "unplugin-icons/vite"
import * as LucideIcons from "lucide-static"
import { defineConfig } from "vite"

// ✅ Build Lucide icon collection
function buildLucideCollection() {
	const icons = {}

	for (const key in LucideIcons) {
		if (key === "default") continue

		let svg = LucideIcons[key]

		if (typeof svg === "string") {
			svg = svg.replace(/stroke-width="2"/g, 'stroke-width="1.5"')
		}

		// Heading1 → heading-1
		const dashWithNum = key
			.replace(/([a-z])([A-Z0-9])/g, "$1-$2")
			.replace(/([0-9])/g, "-$1")
			.toLowerCase()

		// Heading1 → heading1
		const dashNoNum = key
			.replace(/([a-z])([A-Z])/g, "$1-$2")
			.toLowerCase()

		icons[dashWithNum] = svg
		icons[dashNoNum] = svg
	}

	return icons
}

export default defineConfig({
	plugins: [
		frappeui({
			frappeProxy: true,
			jinjaBootData: true,
			lucideIcons: false,
			buildConfig: {
				outDir: "../sva_frappe_hrms/public/frontend",
				indexHtmlPath: "../sva_frappe_hrms/www/frontend.html",
				emptyOutDir: true,
				sourcemap: true,
			},
		}),
		vue(),
		Icons({
			compiler: "vue3",
			autoInstall: true,
		}),
	],
	build: {
		chunkSizeWarningLimit: 1500,
		outDir: "../sva_frappe_hrms/public/frontend",
		emptyOutDir: true,
		target: "es2015",
		sourcemap: true,
	},
	resolve: {
		alias: {
			"@": path.resolve(__dirname, "src"),
			"tailwind.config.js": path.resolve(__dirname, "tailwind.config.js"),
		},
	},
	optimizeDeps: {
		include: [
			"feather-icons",
			"highlight.js/lib/core",
			"interactjs",
			"showdown", // ✅ add this (you had error)
		],
		exclude: ["frappe-ui"],
	},
	server: {
		allowedHosts: true,
	},
})