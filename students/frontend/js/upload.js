async function uploadNote() {
    const file = document.getElementById('pdfFile').files[0];
    const subject = document.getElementById('subject').value;
    const topic = document.getElementById('topic').value;
    
    const formData = new FormData();
    formData.append('file', file);
    formData.append('user_id', 'current_user_id');  // Get from auth
    formData.append('subject', subject);
    formData.append('topic', topic);
    
    try {
        const response = await fetch('http://localhost:5000/api/upload', {
            method: 'POST',
            body: formData
        });
        
        const result = await response.json();
        alert('Uploaded successfully!');
    } catch (error) {
        console.error('Upload failed:', error);
    }
}