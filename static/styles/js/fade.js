document.addEventListener("DOMContentLoaded", () => {
  const alerts = document.querySelectorAll(".auto-dismiss");
  alerts.forEach(alert => {
    setTimeout(() => {
      alert.classList.remove("show");
      alert.classList.add("fade");
    }, 4000); // fades out after 4 seconds
  });
});
