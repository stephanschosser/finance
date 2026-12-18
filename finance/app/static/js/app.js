// Modal management
function showAddTransaction() {
    document.getElementById('add-modal').style.display = 'flex';
}

function hideAddTransaction() {
    document.getElementById('add-modal').style.display = 'none';
    document.getElementById('add-form').reset();
}

// Add transaction form
document.getElementById('add-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const formData = new FormData(e.target);
    const data = {
        date: formData.get('date'),
        description: formData.get('description'),
        amount: parseFloat(formData.get('amount')),
        category_id: formData.get('category_id') || null,
    };

    try {
        const response = await fetch('/api/transactions/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data),
        });

        if (response.ok) {
            hideAddTransaction();
            window.location.reload();
        } else {
            alert('Fehler beim Speichern der Transaktion');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Netzwerkfehler');
    }
});

// Delete transaction
async function deleteTransaction(id) {
    if (!confirm('Wirklich löschen?')) return;

    try {
        const response = await fetch(`/api/transactions/${id}`, {
            method: 'DELETE',
        });

        if (response.ok) {
            window.location.reload();
        } else {
            alert('Fehler beim Löschen');
        }
    } catch (error) {
        console.error('Error:', error);
    }
}

// Assign category to transaction
function assignCategory(transactionId) {
    const categoryId = prompt('Kategorie-ID eingeben (oder Name für neue Kategorie):');
    if (!categoryId) return;

    // For now, just reload - in a full app this would open a modal
    alert('Kategorie-Zuordnung wird in einer späteren Version implementiert');
}

// CSV Import
function showImport() {
    const input = document.createElement('input');
    input.type = 'file';
    input.accept = '.csv';
    input.onchange = async (e) => {
        const file = e.target.files[0];
        if (!file) return;

        const formData = new FormData();
        formData.append('file', file);

        try {
            const response = await fetch('/api/import/csv', {
                method: 'POST',
                body: formData,
            });

            const result = await response.json();
            if (response.ok) {
                alert(`Import erfolgreich: ${result.imported} Transaktionen importiert`);
                window.location.reload();
            } else {
                alert(`Fehler: ${result.detail}`);
            }
        } catch (error) {
            console.error('Error:', error);
            alert('Netzwerkfehler beim Import');
        }
    };
    input.click();
}