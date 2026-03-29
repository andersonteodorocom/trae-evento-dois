// State Management
function setState(stateId) {
    // Hide all states
    document.querySelectorAll('.state-view').forEach(el => {
        el.classList.remove('active');
        el.classList.add('hidden');
    });

    // Show the target state
    const targetState = document.getElementById(`state-${stateId}`);
    if (targetState) {
        targetState.classList.remove('hidden');
        // Small delay to trigger animation
        setTimeout(() => {
            targetState.classList.add('active');
        }, 10);
    }
}

// Fetch Instrument Data from API
async function fetchInstrument() {
    setState('loading');

    try {
        const response = await fetch('/instrumento-disponivel');
        
        if (!response.ok) {
            throw new Error('Network response was not ok');
        }

        const data = await response.json();
        
        // Simulate minimum loading time for better UX (percepção de produto)
        setTimeout(() => {
            populateResultData(data);
            setState('result');
        }, 1500);

    } catch (error) {
        console.error('Error fetching instrument:', error);
        
        // Fallback mockup in case API fails
        const mockData = {
            nome: "Fender Stratocaster",
            preco_dia: 45.00,
            imagem_url: "https://images.unsplash.com/photo-1564186763535-ebb21ef5277f?w=500&q=80"
        };
        
        setTimeout(() => {
            populateResultData(mockData);
            setState('result');
        }, 1500);
    }
}

// Populate Result Card with Data
function populateResultData(data) {
    const instName = document.getElementById('inst-name');
    const instPrice = document.getElementById('inst-price');
    const instImage = document.getElementById('inst-image');

    instName.textContent = data.nome;
    
    // Format price to Brazilian Real format
    const formattedPrice = parseFloat(data.preco_dia).toLocaleString('pt-BR', {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    });
    instPrice.textContent = formattedPrice;

    // Set image if available
    if (data.imagem_url) {
        instImage.src = data.imagem_url;
        instImage.alt = data.nome;
    } else {
        // Fallback image
        instImage.src = "https://images.unsplash.com/photo-1511379938547-c1f69419868d?w=500&q=80";
        instImage.alt = "Instrumento Musical";
    }
}

// Action Handlers
function confirmReservation() {
    setState('confirmed');
}

function resetFlow() {
    setState('idle');
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    setState('idle');
});
