document.addEventListener("DOMContentLoaded", () => {
    const buttons = document.querySelectorAll(".bookBtn");
  
    buttons.forEach(btn => {
      btn.addEventListener("mouseover", () => {
        btn.style.backgroundColor = "#007bff";
        btn.style.color = "white";
        btn.style.transform = "scale(1.1)";
      });
  
      btn.addEventListener("mouseout", () => {
        btn.style.backgroundColor = "white";
        btn.style.color = "#007bff";
        btn.style.transform = "scale(1)";
      });
    });
  });