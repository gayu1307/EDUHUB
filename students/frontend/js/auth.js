// ===============================
// Firebase Auth Configuration
// ===============================
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js";
import {
  getAuth,
  signInWithEmailAndPassword,
  createUserWithEmailAndPassword,
  signOut,
  onAuthStateChanged
} from "https://www.gstatic.com/firebasejs/10.7.1/firebase-auth.js";

// 🔹 Replace with your Firebase config
const firebaseConfig = {
  apiKey: "AIzaSyAho3D7omhTxQs9Ze3AYZ_lXJ0v8n2Dsb0",
  authDomain: "eduhub-108cb.firebaseapp.com",
  projectId: "eduhub-108cb"
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);
const auth = getAuth(app);

// ===============================
// LOGIN
// ===============================
window.loginUser = async function () {
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;

  if (!email || !password) {
    alert("Please enter email and password");
    return;
  }

  try {
    const userCredential = await signInWithEmailAndPassword(auth, email, password);
    const user = userCredential.user;

    // Save user info for backend usage
    localStorage.setItem("eduhub_user_id", user.uid);
    localStorage.setItem("eduhub_user_email", user.email);

    alert("Login successful!");
    window.location.href = "index.html";

  } catch (error) {
    alert(error.message);
  }
};

// ===============================
// SIGN UP
// ===============================
window.signupUser = async function () {
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;

  if (!email || !password) {
    alert("Please fill all fields");
    return;
  }

  try {
    const userCredential = await createUserWithEmailAndPassword(auth, email, password);
    const user = userCredential.user;

    localStorage.setItem("eduhub_user_id", user.uid);
    localStorage.setItem("eduhub_user_email", user.email);

    alert("Account created successfully!");
    window.location.href = "index.html";

  } catch (error) {
    alert(error.message);
  }
};

// ===============================
// LOGOUT
// ===============================
window.logoutUser = async function () {
  await signOut(auth);
  localStorage.clear();
  alert("Logged out");
  window.location.href = "login.html";
};

// ===============================
// AUTH STATE CHECK
// ===============================
onAuthStateChanged(auth, (user) => {
  if (user) {
    console.log("User logged in:", user.email);
  } else {
    console.log("User not logged in");
  }
});