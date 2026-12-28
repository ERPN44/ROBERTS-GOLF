import "./styles.css";
import { firebaseReady } from "./firebase.js";

document.querySelector("#app").innerHTML = `
  <main class="page">
    <header><div class="mark">RG</div><div><strong>ROBERTS GOLF</strong><small>Administración del grupo</small></div></header>
    <section class="hero">
      <p class="eyebrow">PLATAFORMA DEL GRUPO</p>
      <h1>Scores, jornadas y cuentas en un solo lugar.</h1>
      <p>Base de aplicación conectable a Firebase.</p>
      <div class="status"><span class="dot"></span> Firebase: ${firebaseReady ? "configuración web cargada" : "falta completar .env.local"}</div>
    </section>
    <section class="grid">
      <article><span>⛳</span><h2>Jornadas</h2><p>Tarjetas y resultados.</p></article>
      <article><span>♙</span><h2>Jugadores</h2><p>Altas, bajas y reingresos con historial.</p></article>
      <article><span>＄</span><h2>Cuentas</h2><p>Movimientos y autorizaciones.</p></article>
      <article><span>▤</span><h2>Reportes</h2><p>Historial y estadísticas.</p></article>
    </section>
    <footer>ROBERTS GOLF · v0.3.1 · Firebase</footer>
  </main>`;
