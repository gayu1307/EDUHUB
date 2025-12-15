import { initializeApp } from 'https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js';
import { getAuth } from 'https://www.gstatic.com/firebasejs/10.7.1/firebase-auth.js';

const firebaseConfig = {
    apiKey: "AIzaSyAho3D7omhTxQs9Ze3AYZ_lXJ0v8n2Dsb0",
    authDomain: "eduhub-108cb.firebaseapp.com",
    projectId: "eduhub-108cb",
    storageBucket: "eduhub-108cb.firebasestorage.app"
};

const app = initializeApp(firebaseConfig);
export const auth = getAuth(app);