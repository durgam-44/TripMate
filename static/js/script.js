function toggleSidebar() {
    const sidebar = document.getElementById("sidebar");
    const main = document.getElementById("main");
    const overlay = document.getElementById("overlay");

    sidebar.classList.toggle("active");
    main.classList.toggle("shift");
    overlay.classList.toggle("active");
}