import json
from flask import Flask, render_template_string
from waitress import serve

# --- Flask Configuration ---
app = Flask(__name__)

# The entire web application (HTML/CSS/JS/Three.js) is embedded here.
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Bitcoin Apex Ticker 2009-2042</title>
    <!-- Tailwind CSS CDN for styling the overlay -->
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        body { margin: 0; overflow: hidden; background-color: #0d011c; font-family: 'Inter', sans-serif; }
        canvas { display: block; }
        #container { position: relative; width: 100vw; height: 100vh; }
        #price-overlay {
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            pointer-events: none;
            text-align: center;
            z-index: 10;
        }
        .text-glow {
            text-shadow: 0 0 10px #0ff, 0 0 20px #f0f, 0 0 30px #0ff;
            animation: pulse-glow 2s infinite alternate;
        }
        @keyframes pulse-glow {
            0% { text-shadow: 0 0 8px rgba(255, 0, 255, 0.7), 0 0 16px rgba(0, 255, 255, 0.5); }
            100% { text-shadow: 0 0 16px rgba(0, 255, 255, 1), 0 0 32px rgba(255, 0, 255, 0.8); }
        }
        /* Custom Neon Grid Colors */
        .neon-lime-green { color: #ccff00; }
        .neon-hot-pink { color: #ff33cc; }
        .neon-light-blue { color: #33ccff; }
        .neon-pale-yellow { color: #ffff99; }
    </style>
</head>
<body>
    <div id="container">
        <!-- Overlay for the high-impact, real-time price display -->
        <div id="price-overlay" class="p-8 rounded-xl backdrop-blur-sm bg-black bg-opacity-30 border border-opacity-20 border-white shadow-2xl">
            <p class="text-xl font-bold text-neon-light-blue mb-2">LIVE BTC/USD</p>
            <h1 id="price-ticker" class="text-7xl font-extrabold text-neon-lime-green text-glow transition-colors duration-500 ease-in-out">
                $LOADING...
            </h1>
            <div class="mt-6 border-t border-gray-700 pt-4">
                <p class="text-sm font-mono neon-hot-pink">
                    START (2009): $$0 \text{ USD}$$
                </p>
                <p class="text-sm font-mono neon-hot-pink mt-1">
                    APEX (2042): $$1,700,087 \text{ USD}$$
                </p>
                <p id="timeline-status" class="text-sm font-mono neon-light-blue mt-1"></p>
            </div>
        </div>
    </div>

    <!-- Three.js CDN -->
    <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
    <!-- Optional: OrbitControls for user interaction -->
    <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"></script>
    
    <script>
        // --- Global Variables ---
        let scene, camera, renderer, pulseLights = [], coreSphere, projectionLine;
        const container = document.getElementById('container');
        const priceTicker = document.getElementById('price-ticker');
        const timelineStatus = document.getElementById('timeline-status');

        const NEON_COLORS = [0xccff00, 0xff33cc, 0x33ccff, 0xffff99]; // Lime, Hot Pink, Light Blue, Pale Yellow
        const APEX_PRICE = 1700087;
        const START_YEAR = 2009;
        const APEX_YEAR = 2042;
        
        // --- Setup Function ---
        function init() {
            // 1. Scene Setup
            scene = new THREE.Scene();
            scene.fog = new THREE.Fog(0x0d011c, 1, 100);

            // 2. Camera Setup
            camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 1000);
            camera.position.set(0, 10, 20);

            // 3. Renderer Setup
            renderer = new THREE.WebGLRenderer({ antialias: true });
            renderer.setSize(window.innerWidth, window.innerHeight);
            renderer.setPixelRatio(window.devicePixelRatio);
            renderer.shadowMap.enabled = true;
            container.appendChild(renderer.domElement);
            
            // Orbit Controls for 360 view
            const controls = new THREE.OrbitControls(camera, renderer.domElement);
            controls.enableDamping = true;
            controls.dampingFactor = 0.05;
            controls.screenSpacePanning = false;
            controls.minDistance = 10;
            controls.maxDistance = 50;

            // 4. Create Core Rotating Ticker Object (Symbolic)
            const coreMaterial = new THREE.MeshPhysicalMaterial({
                color: 0xffffff,
                emissive: 0xccff00, // Lime Green Emission
                emissiveIntensity: 1.5,
                metalness: 0.8,
                roughness: 0.1,
            });
            coreSphere = new THREE.Mesh(new THREE.IcosahedronGeometry(4, 1), coreMaterial);
            coreSphere.rotation.x = 0.5;
            coreSphere.rotation.z = 0.5;
            scene.add(coreSphere);

            // 5. Electric Pulse Background (Flashing Lights)
            for (let i = 0; i < 8; i++) {
                const light = new THREE.PointLight(NEON_COLORS[i % NEON_COLORS.length], 2, 50);
                light.position.set(
                    (Math.random() - 0.5) * 40,
                    (Math.random() - 0.5) * 40,
                    (Math.random() - 0.5) * 40
                );
                light.castShadow = true;
                scene.add(light);
                pulseLights.push(light);
            }

            // 6. Create 2009-2042 Projection Grid & Curve
            createProjectionGrid();
            createProjectionCurve();
            
            // 7. Add event listeners
            window.addEventListener('resize', onWindowResize, false);
            
            // Start data fetching
            fetchBitcoinPrice();
            setInterval(fetchBitcoinPrice, 15000); // Update price every 15 seconds
        }

        // --- Projection Visualization ---
        function createProjectionGrid() {
            // Base Grid (X-Z plane)
            const gridHelper = new THREE.GridHelper(50, 50, 0x33ccff, 0xff33cc);
            scene.add(gridHelper);

            // Axis labels (conceptual, non-interactive)
            const xMat = new THREE.MeshBasicMaterial({ color: 0xccff00, emissive: 0xccff00, transparent: true, opacity: 0.5 });
            const yMat = new THREE.MeshBasicMaterial({ color: 0xff33cc, emissive: 0xff33cc, transparent: true, opacity: 0.5 });
            
            // X-Axis (Time: 2009 to 2042)
            const xAxis = new THREE.Mesh(new THREE.BoxGeometry(50, 0.1, 0.1), xMat);
            xAxis.position.set(0, 0, 0);
            scene.add(xAxis);

            // Y-Axis (Price: 0 to $1.7M)
            const yAxis = new THREE.Mesh(new THREE.BoxGeometry(0.1, 30, 0.1), yMat);
            yAxis.position.set(-25, 15, 0);
            scene.add(yAxis);
        }

        function createProjectionCurve() {
            // Simulating exponential growth path (Price ratio plot)
            const points = [];
            const segments = 50;
            const yMax = 30; // Max height in 3D scene
            const xMax = 50; // Max width in 3D scene (2009 to 2042)

            for (let i = 0; i <= segments; i++) {
                const x = (i / segments) * xMax; // 0 to 50
                // Exponential-like curve (simulating growth ratio)
                let y = Math.pow(i / segments, 3) * yMax; 
                points.push(new THREE.Vector3(x - (xMax / 2), y, 0));
            }

            const geometry = new THREE.BufferGeometry().setFromPoints(points);
            const material = new THREE.LineBasicMaterial({
                color: 0xffffff,
                linewidth: 2,
                emissive: 0x33ccff,
                transparent: true,
                opacity: 0.8,
            });

            projectionLine = new THREE.Line(geometry, material);
            scene.add(projectionLine);
        }


        // --- Data Fetching ---
        async function fetchBitcoinPrice() {
            const apiUrl = 'https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd';
            
            try {
                const response = await fetch(apiUrl);
                if (!response.ok) throw new Error('Network response was not ok');
                
                const data = await response.json();
                const price = data.bitcoin.usd;
                
                const formattedPrice = new Intl.NumberFormat('en-US', {
                    style: 'currency',
                    currency: 'USD',
                    minimumFractionDigits: 2,
                    maximumFractionDigits: 2,
                }).format(price);

                priceTicker.innerHTML = formattedPrice;
                updateTimelineStatus(price);
                
            } catch (error) {
                console.error("Error fetching Bitcoin price:", error);
                priceTicker.innerHTML = "API ERROR";
            }
        }

        function updateTimelineStatus(currentPrice) {
            const currentYear = new Date().getFullYear();
            const yearsElapsed = currentYear - START_YEAR;
            const totalDuration = APEX_YEAR - START_YEAR;
            
            let progress = Math.min(1, yearsElapsed / totalDuration);
            let percentProgress = (progress * 100).toFixed(2);
            
            let priceProjectionStatus = '';
            
            if (currentPrice > APEX_PRICE) {
                 // Hypothetical case
                priceProjectionStatus = 'APEX SURPASSED: DATA BREAKING LIMITS';
                priceTicker.classList.add('text-neon-hot-pink');
                priceTicker.classList.remove('text-neon-lime-green');
            } else if (yearsElapsed < 0) {
                 priceProjectionStatus = 'YEAR 2009 NOT YET REACHED'; // Should not happen
            } else if (yearsElapsed >= totalDuration) {
                priceProjectionStatus = 'TIMELINE COMPLETE (2042)';
            } else {
                const projection = ((currentPrice / APEX_PRICE) * 100).toFixed(2);
                priceProjectionStatus = `TIME PROGRESS: ${percentProgress}%. PRICE RATIO: ${projection}%`;
                priceTicker.classList.add('text-neon-lime-green');
                priceTicker.classList.remove('text-neon-hot-pink');
            }
            
            timelineStatus.innerText = priceProjectionStatus;
        }

        // --- Animation Loop ---
        let clock = new THREE.Clock();
        
        function animate() {
            requestAnimationFrame(animate);

            const elapsedTime = clock.getElapsedTime();
            
            // 360 Rotation for the central ticker object
            coreSphere.rotation.y += 0.005;
            coreSphere.rotation.x = Math.sin(elapsedTime * 0.2) * 0.1;

            // Electric Pulse Effect (Flashing lights)
            pulseLights.forEach((light, index) => {
                // Change light intensity and color slightly over time
                light.intensity = 2 + Math.sin(elapsedTime * 5 + index) * 1.5;
                
                // Color cycling for the 'flashing vibrant electric pulses'
                const colorIndex = Math.floor((elapsedTime * 0.5 + index * 0.5) % NEON_COLORS.length);
                light.color.setHex(NEON_COLORS[colorIndex]);
                
                // Light movement
                light.position.x = Math.sin(elapsedTime * 0.3 + index) * 20;
                light.position.y = Math.cos(elapsedTime * 0.4 + index) * 15 + 10;
                light.position.z = Math.sin(elapsedTime * 0.2 + index) * 10;
            });
            
            renderer.render(scene, camera);
        }

        // --- Event Handlers ---
        function onWindowResize() {
            camera.aspect = window.innerWidth / window.innerHeight;
            camera.updateProjectionMatrix();
            renderer.setSize(window.innerWidth, window.innerHeight);
        }
        
        window.onload = function () {
            init();
            animate();
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    """Serves the main 3D price ticker page."""
    return render_template_string(HTML_TEMPLATE)

# --- Run the Application ---
if __name__ == '__main__':
    # Using waitress for professional-grade serving
    # To run locally, save this as app.py and execute: python app.py
    print("🚀 Starting Flask application on http://127.0.0.1:5000")
    # For local development, use app.run(debug=True)
    # For deployment in a secure environment like Canvas, use waitress.
    # serve(app, host='0.0.0.0', port=5000)
    app.run(debug=True)
