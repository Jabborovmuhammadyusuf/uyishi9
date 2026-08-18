document.addEventListener("DOMContentLoaded", function () {

    const searchInput = document.querySelector("#searchInput");
    const phones = document.querySelectorAll(".phone-card");
    const categoryLinks = document.querySelectorAll(".category-link");

    // =========================
    // SEARCH FUNKSIYASI
    // =========================
    if (searchInput) {

        searchInput.addEventListener("input", function () {

            const searchText = this.value.toLowerCase().trim();
            let foundPhones = 0;

            phones.forEach(function (phone) {

                // Elementlarni xavfsiz ushlab olish
                const nameElement = phone.querySelector(".phone-name");
                const categoryElement = phone.querySelector(".category");

                const title = nameElement ? nameElement.textContent.toLowerCase() : "";
                const category = categoryElement ? categoryElement.textContent.toLowerCase() : "";

                if (title.includes(searchText) || category.includes(searchText)) {
                    phone.style.display = "block";
                    foundPhones++;
                } else {
                    phone.style.display = "none";
                }

            });

            showNoResults(foundPhones);

        });

    }


    // =========================
    // KATEGORIYA FILTERI
    // =========================
    categoryLinks.forEach(function (link) {

        link.addEventListener("click", function (event) {

            event.preventDefault();

            const selectedCategory = this.dataset.category.toLowerCase();

            categoryLinks.forEach(function (item) {
                item.classList.remove("active");
            });

            this.classList.add("active");

            let foundPhones = 0;

            phones.forEach(function (phone) {

                const phoneCategory = phone.dataset.category ? phone.dataset.category.toLowerCase() : "";

                if (selectedCategory === "all" || phoneCategory === selectedCategory) {
                    phone.style.display = "block";
                    foundPhones++;
                } else {
                    phone.style.display = "none";
                }

            });

            if (searchInput) {
                searchInput.value = "";
            }

            showNoResults(foundPhones);

        });

    });


    // =========================
    // TOPILMADI XABARI
    // =========================
    function showNoResults(count) {

        let message = document.querySelector(".no-results");
        const container = document.querySelector(".phones-container");

        if (count === 0) {
            if (!message && container) {
                message = document.createElement("div");
                message.className = "no-results";
                message.textContent = "So'rovingiz bo'yicha hech qanday telefon topilmadi.";
                container.appendChild(message);
            }
        } else {
            if (message) {
                message.remove();
            }
        }

    }

});