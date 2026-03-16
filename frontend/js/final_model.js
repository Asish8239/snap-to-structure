let scene, camera, renderer, controls, mesh;

function initViewer() {

    const container = document.getElementById("viewer");

    scene = new THREE.Scene();
    scene.background = new THREE.Color(0x111111);

    camera = new THREE.PerspectiveCamera(
        60,
        container.clientWidth / container.clientHeight,
        0.1,
        1000
    );

    camera.position.set(0, 1.5, 3);

    renderer = new THREE.WebGLRenderer({ antialias: true });
    renderer.setSize(container.clientWidth, container.clientHeight);

    container.appendChild(renderer.domElement);

    controls = new THREE.OrbitControls(camera, renderer.domElement);

    const light = new THREE.AmbientLight(0xffffff, 0.8);
    scene.add(light);

    const dir = new THREE.DirectionalLight(0xffffff, 1);
    dir.position.set(5, 10, 7);
    scene.add(dir);

    const grid = new THREE.GridHelper(10, 10);
    scene.add(grid);

    animate();
}

function animate() {

    requestAnimationFrame(animate);

    if (mesh) {
        mesh.rotation.y += 0.005;
    }

    controls.update();
    renderer.render(scene, camera);
}

async function startReconstruction() {

    const fileInput = document.getElementById("imageUpload");

    if (!fileInput.files.length) {
        alert("Upload an image first");
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    const response = await fetch("http://127.0.0.1:8000/reconstruct", {
        method: "POST",
        body: formData
    });

    const data = await response.json();

    loadModel(data.mesh);
}

function loadModel(url) {

    const loader = new THREE.OBJLoader();

    loader.load(
        url,
        function (object) {

            if (mesh) scene.remove(mesh);

            mesh = object;

            mesh.scale.set(1, 1, 1);

            scene.add(mesh);

        },
        undefined,
        function (error) {
            console.error("Error loading model:", error);
        }
    );
}

window.onload = initViewer;