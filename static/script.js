document.getElementById('automation-form').addEventListener('submit', async function(event) {
    event.preventDefault();

    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    const location = document.getElementById('location').value;
    const submitButton = document.getElementById('submit-button');
    const buttonText = document.getElementById('button-text');
    const loadingSpinner = document.getElementById('loading-spinner');
    const statusMessage = document.getElementById('status-message');
    const internshipList = document.getElementById('internship-list');

    // Show loading state
    submitButton.disabled = true;
    buttonText.textContent = "Searching...";
    loadingSpinner.classList.remove('hidden');
    statusMessage.textContent = "Searching for internships...";
    internshipList.innerHTML = '';

    try {
        const response = await fetch('/run-automation', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email: email, password: password, location: location })
        });

        const result = await response.json();

        if (response.ok && result.status === 'success') {
            if (result.data && result.data.length > 0) {
                statusMessage.textContent = `Found ${result.data.length} internships:`;
                result.data.forEach(internship => {
                    const card = document.createElement('div');
                    card.className = 'p-4 bg-white border border-gray-200 rounded-lg shadow-sm';
                    card.innerHTML = `
                        <h3 class="text-md font-bold text-gray-800">${internship.title}</h3>
                        <p class="text-sm text-gray-600 mt-1">Company: ${internship.company}</p>
                        <p class="text-sm text-gray-600">Location: ${internship.location}</p>
                        ${internship.link ? `<a href="${internship.link}" target="_blank" class="text-blue-500 hover:underline text-sm mt-1 inline-block">View Details</a>` : ''}
                    `;
                    internshipList.appendChild(card);
                });
            } else {
                statusMessage.textContent = 'No internships found for the specified location.';
                internshipList.innerHTML = '<p class="text-gray-500 text-center">No internships found.</p>';
            }
        } else {
            statusMessage.textContent = `Error: ${result.message || 'Unknown error'}`;
            internshipList.innerHTML = '<p class="text-red-500 text-center">An error occurred during the search. Please check your inputs.</p>';
        }

    } catch (error) {
        statusMessage.textContent = `An unexpected error occurred: ${error.message}`;
        internshipList.innerHTML = '<p class="text-red-500 text-center">Please check your backend logs for more details.</p>';
    } finally {
        submitButton.disabled = false;
        buttonText.textContent = "Start Search";
        loadingSpinner.classList.add('hidden');
    }
});
