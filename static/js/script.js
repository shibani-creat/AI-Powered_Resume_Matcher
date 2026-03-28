document.getElementById('uploadForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const form = e.target;
    const formData = new FormData(form);
    const submitBtn = document.getElementById('submitBtn');
    const loading = document.getElementById('loading');
    const results = document.getElementById('results');
    
    // UI state updates
    submitBtn.disabled = true;
    submitBtn.textContent = "Processing...";
    loading.classList.remove('hidden');
    results.classList.add('hidden');
    
    try {
        const response = await fetch('/api/match', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'Something went wrong');
        }
        
        // Populate results
        document.getElementById('matchScore').textContent = data.score;
        
        // Color score circle based on score
        const scoreCircle = document.getElementById('scoreCircle');
        if (data.score >= 70) scoreCircle.style.backgroundColor = '#10b981'; // Green
        else if (data.score >= 40) scoreCircle.style.backgroundColor = '#f59e0b'; // Yellow
        else scoreCircle.style.backgroundColor = '#ef4444'; // Red
        
        // Populate matched skills
        const matchedContainer = document.getElementById('matchedSkillsList');
        matchedContainer.innerHTML = '';
        if (data.matched_skills.length === 0) {
            matchedContainer.innerHTML = '<span class="text-muted">No exact keyword matches found.</span>';
        } else {
            data.matched_skills.forEach(skill => {
                const tag = document.createElement('span');
                tag.className = 'tag matched';
                tag.textContent = skill;
                matchedContainer.appendChild(tag);
            });
        }
        
        // Populate missing skills
        const missingContainer = document.getElementById('missingSkillsList');
        missingContainer.innerHTML = '';
        if (data.missing_skills.length === 0) {
            missingContainer.innerHTML = '<span class="text-muted">No prominent missing skills identified!</span>';
        } else {
            data.missing_skills.forEach(skill => {
                const tag = document.createElement('span');
                tag.className = 'tag missing';
                tag.textContent = skill;
                missingContainer.appendChild(tag);
            });
        }
        
        // Populate AI suggestions (Replace linebreaks with HTML elements)
        const aiContainer = document.getElementById('aiSuggestions');
        let htmlSuggestions = data.suggestions.replace(/\n\n/g, '<br><br>').replace(/\n/g, '<br>');
        aiContainer.innerHTML = `<p>${htmlSuggestions}</p>`;
        
        // Show results
        results.classList.remove('hidden');
        
    } catch (error) {
        alert(error.message);
    } finally {
        submitBtn.disabled = false;
        submitBtn.textContent = "Analyze Match";
        loading.classList.add('hidden');
    }
});
