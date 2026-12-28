import "./styles.css";
import { onAuthStateChanged, signInWithEmailAndPassword, signOut } from "firebase/auth";
import { doc, getDoc, setDoc, serverTimestamp } from "firebase/firestore";
import { auth, db, firebaseReady } from "./firebase.js";
const ADMIN_EMAIL = "emilioperez8114@gmail.com";
const root = document.querySelector("#app");
function shell(content) { root.innerHTML = `<main class="page"><header><div class="mark">RG</div><div><strong>ROBERTS GOLF</strong><small>Administración del grupo</small></div></header>${content}<footer>ROBERTS GOLF · v0.4.0 · Acceso y roles iniciales</footer></main>`; }
function renderSetupError() { shell(`<section class="panel"><p class="eyebrow">CONFIGURACIÓN</p><h1>Falta conectar Firebase</h1><p>Completa las variables VITE_FIREBASE_* en .env.local y vuelve a publicar.</p></section>`); }
function renderLogin() {
 shell(`<section class="auth-panel"><p class="eyebrow">ACCESO PRIVADO</p><h1>ROBERTS GOLF</h1><p>Ingresa con la cuenta autorizada.</p><form id="login-form"><label>Correo electrónico<input id="email" type="email" autocomplete="username" value="${ADMIN_EMAIL}" required></label><label>Contraseña<input id="password" type="password" autocomplete="current-password" required></label><button type="submit">Iniciar sesión</button><p id="message" class="message" role="status"></p></form></section>`);
 document.querySelector("#login-form").addEventListener("submit", async e => { e.preventDefault(); const b=e.currentTarget.querySelector("button"); b.disabled=true; b.textContent="Validando…"; try { await signInWithEmailAndPassword(auth,document.querySelector("#email").value.trim(),document.querySelector("#password").value); } catch(err) { const m=document.querySelector("#message"); if(m)m.textContent=err.code==="auth/invalid-credential"?"Correo o contraseña incorrectos.":"No se pudo iniciar sesión. Verifica Authentication."; b.disabled=false;b.textContent="Iniciar sesión"; } });
}
async function renderUser(user) {
 shell(`<section class="panel"><p class="eyebrow">SESIÓN ACTIVA</p><h1>Verificando permisos…</h1></section>`);
 try {
  const ref=doc(db,"roles",user.uid); let snap=await getDoc(ref);
  if(!snap.exists() && user.email?.toLowerCase()===ADMIN_EMAIL && user.emailVerified) { await setDoc(ref,{email:ADMIN_EMAIL,role:"administrador_general",active:true,createdAt:serverTimestamp()}); snap=await getDoc(ref); }
  if(!snap.exists()) { shell(`<section class="panel"><p class="eyebrow">ACCESO PENDIENTE</p><h1>Cuenta sin permisos</h1><p>Verifica el correo en Firebase Authentication. Solo el correo designado y verificado puede inicializar el rol de Administrador General.</p><button id="logout">Cerrar sesión</button></section>`); document.querySelector("#logout").onclick=()=>signOut(auth); return; }
  const role=snap.data(); if(!role.active) throw new Error("Esta cuenta está desactivada.");
  shell(`<section class="hero"><p class="eyebrow">BIENVENIDO</p><h1>ROBERTS GOLF</h1><p>${user.email}</p><div class="status"><span class="dot"></span>Administrador General</div></section><section class="panel"><h2>Acceso inicial configurado</h2><p>La sesión y el rol están verificados. Los módulos de jugadores, jornadas, resultados y cuentas aún están pendientes de implementación.</p><button id="logout">Cerrar sesión</button></section>`);
  document.querySelector("#logout").onclick=()=>signOut(auth);
 } catch(err) { shell(`<section class="panel"><p class="eyebrow">NO SE PUDO VERIFICAR EL ACCESO</p><h1>Revisa la configuración</h1><p>${err.message}</p><button id="logout">Cerrar sesión</button></section>`); document.querySelector("#logout").onclick=()=>signOut(auth); }
}
if(!firebaseReady) renderSetupError(); else { renderLogin(); onAuthStateChanged(auth,user=>user?renderUser(user):renderLogin()); }
