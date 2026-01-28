document.addEventListener('DOMContentLoaded', () => {
    // Set default dates
    const today = new Date();
    const nextYear = new Date();
    nextYear.setFullYear(today.getFullYear() + 1);

    const formatDate = (date) => date.toISOString().split('T')[0];

    document.getElementById('start_date').value = formatDate(today);
    document.getElementById('end_date').value = formatDate(nextYear);

    const form = document.getElementById('valuation-form');
    const calcBtn = document.getElementById('calc-btn');
    const errorMsg = document.getElementById('error-message');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        // Add loading state
        calcBtn.style.opacity = '0.7';
        calcBtn.querySelector('span').textContent = 'Calculating...';
        errorMsg.textContent = '';

        const formData = new FormData(form);
        const data = {
            principal: formData.get('principal'),
            start_date: formData.get('start_date'),
            end_date: formData.get('end_date'),
            fixed_rate: parseFloat(formData.get('fixed_rate')) / 100,
            jibar_rate: parseFloat(formData.get('jibar_rate')) / 100,
            zaronia_spread: parseFloat(formData.get('zaronia_spread')) / 10000 // bps to decimal
        };

        try {
            const response = await fetch('/api/calculate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });

            const result = await response.json();

            if (result.success) {
                updateUI(result.formatted_results);
            } else {
                errorMsg.textContent = result.error || 'An error occurred';
            }
        } catch (error) {
            console.error('Error:', error);
            errorMsg.textContent = 'Failed to connect to server.';
        } finally {
            // Restore button state
            calcBtn.style.opacity = '1';
            calcBtn.querySelector('span').textContent = 'Calculate Valuation';
        }
    });

    function updateUI(data) {
        document.getElementById('res-fixed').textContent = 'R ' + data['Fixed Leg Interest'];
        document.getElementById('res-jibar').textContent = 'R ' + data['JIBAR Floating Interest'];
        document.getElementById('res-zaronia').textContent = 'R ' + data['ZARONIA Floating Interest'];

        const diffEl = document.getElementById('res-diff');
        diffEl.textContent = 'R ' + data['Difference (JIBAR - ZARONIA)'];

        // Add visual cue for diff (Green if positive? Depend on context, let's keep it neutral styled for now)

        document.getElementById('res-impact').textContent = data['Financial Impact'];
    }

    const downloadBtn = document.getElementById('download-btn');
    downloadBtn.addEventListener('click', async () => {
        const formData = new FormData(form);
        const data = {
            principal: formData.get('principal'),
            start_date: formData.get('start_date'),
            end_date: formData.get('end_date'),
            fixed_rate: parseFloat(formData.get('fixed_rate')) / 100,
            jibar_rate: parseFloat(formData.get('jibar_rate')) / 100,
            zaronia_spread: parseFloat(formData.get('zaronia_spread')) / 10000
        };

        try {
            downloadBtn.textContent = 'Generating...';
            const response = await fetch('/api/export', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });

            const result = await response.json();

            if (result.success) {
                // Trigger download
                const blob = new Blob([result.csv_content], { type: 'text/csv' });
                const url = window.URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.href = url;
                a.download = result.filename;
                document.body.appendChild(a);
                a.click();
                a.remove();
            } else {
                errorMsg.textContent = result.error || 'Export failed';
            }
        } catch (error) {
            console.error('Export Error:', error);
            errorMsg.textContent = 'Export failed.';
        } finally {
            downloadBtn.textContent = 'Download Report';
        }
    });
});
