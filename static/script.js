// Cuando el documento cargue, pedimos los objetivos a Python
document.addEventListener('DOMContentLoaded', () => {
    cargarObjetivos();
});

// Función para pedir los datos al servidor Python (GET)
async function cargarObjetivos() {
    try {
        const respuesta = await fetch('/api/objetivos');
        const objetivos = await respuesta.json();
        renderizarObjetivos(objetivos);
    } catch (error) {
        console.error("Error al cargar los objetivos:", error);
    }
}

// Función para inyectar los datos en el HTML
function renderizarObjetivos(objetivos) {
    const contenedor = document.getElementById('lista-objetivos');
    contenedor.innerHTML = ''; // Limpiamos antes de dibujar

    objetivos.forEach(obj => {
        // Creamos una tarjeta HTML para cada objetivo
        const tarjeta = document.createElement('div');
        tarjeta.className = 'tarjeta-objetivo';
        
        // Aquí es donde puedes jugar con animaciones CSS usando la propiedad width y el porcentaje
        tarjeta.innerHTML = `
            <h3>${obj.nombre}</h3>
            <p class="destino">${obj.destino}</p>
            <div class="progreso-contenedor">
                <div class="barra-progreso" style="width: ${obj.porcentaje}%"></div>
            </div>
            <div class="estadisticas">
                <span>Ahorrado: $${obj.total_ahorrado.toFixed(2)}</span>
                <span>Meta: $${obj.monto_total.toFixed(2)}</span>
            </div>
            <p class="porcentaje-texto">${obj.porcentaje.toFixed(1)}% Completado</p>
        `;
        
        contenedor.appendChild(tarjeta);
    });
}

// Evento para capturar el formulario y enviarlo a Python (POST)
document.getElementById('form-objetivo').addEventListener('submit', async (e) => {
    e.preventDefault(); // Evita que la página se recargue

    const nuevoObjetivo = {
        nombre: document.getElementById('nombre').value,
        destino: document.getElementById('destino').value,
        monto_total: document.getElementById('monto').value
    };

    // Enviamos el dato a Python
    await fetch('/api/objetivos', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(nuevoObjetivo)
    });

    // Limpiamos el formulario y recargamos la lista
    document.getElementById('form-objetivo').reset();
    cargarObjetivos(); 
});