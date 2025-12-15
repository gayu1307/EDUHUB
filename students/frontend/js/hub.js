async function loadNotes() {
    try {
        const response = await fetch('http://localhost:5000/api/notes');
        const notes = await response.json();
        
        const container = document.getElementById('notesGrid');
        container.innerHTML = notes.map(note => `
            <div class="note-card">
                <h3>${note.topic}</h3>
                <p>${note.subject}</p>
                <a href="${note.file_url}" target="_blank">View PDF</a>
                <button onclick="generateFromNote('${note.id}')">Generate Questions</button>
                <span>👍 ${note.votes}</span>
            </div>
        `).join('');
    } catch (error) {
        console.error('Failed to load notes:', error);
    }
}

loadNotes();