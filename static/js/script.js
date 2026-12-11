document.addEventListener("DOMContentLoaded", function () {
    const searchInput = document.querySelector("#doctorSearchInput");
    const specializationSelect = document.querySelector("#specializationFilter");
    const searchButton = document.querySelector("#doctorSearchButton");
    const cards = Array.from(document.querySelectorAll(".doctor-card"));
    const emptyMessage = document.querySelector("#noDoctorResults");

    if (!searchInput || !specializationSelect || !searchButton || !cards.length) return;

    function searchDoctors() {
        const name = searchInput.value.trim().toLowerCase();
        const specialization = specializationSelect.value.trim().toLowerCase();
        let count = 0;

        cards.forEach(card => {
            const doctorName = (card.dataset.name || "").toLowerCase();
            const doctorSpecialization = (card.dataset.specialization || "").toLowerCase();
            const visible = doctorName.includes(name) &&
                (!specialization || doctorSpecialization === specialization);
            card.style.display = visible ? "flex" : "none";
            if (visible) count++;
        });
        if (emptyMessage) emptyMessage.style.display = count ? "none" : "block";
    }

    searchButton.addEventListener("click", searchDoctors);
    searchInput.addEventListener("keydown", event => {
        if (event.key === "Enter") searchDoctors();
    });
    specializationSelect.addEventListener("change", searchDoctors);

    document.querySelectorAll(".specialization-card[data-specialization]").forEach(card => {
        card.addEventListener("click", () => {
            specializationSelect.value = card.dataset.specialization;
            searchDoctors();
            document.querySelector("#doctors")?.scrollIntoView({ behavior: "smooth" });
        });
    });
});
