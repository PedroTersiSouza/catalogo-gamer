document.addEventListener("DOMContentLoaded", () => {
    const statusField = document.querySelector("#id_status");
    const ownershipField = document.querySelector("#id_ownership_format");

    const reviewGroup = document.querySelector(".inline-group");
    const platformRow = document.querySelector(".form-row.field-owned_platform");

    function updateReview() {
        if (!reviewGroup || !statusField) return;
        const completed = statusField.value === "COMPLETED";
        reviewGroup.style.display = completed ? "" : "none";
    }

    function updatePlatform() {
        if (!platformRow || !ownershipField) return;
        const ownsGame = ownershipField.value !== "NONE";
        platformRow.style.display = ownsGame ? "" : "none";

        if (!ownsGame) {
            const select = platformRow.querySelector("select");
            if (select) select.value = "";
        }
    }

    statusField?.addEventListener("change", updateReview);
    ownershipField?.addEventListener("change", updatePlatform);

    updateReview();
    updatePlatform();
});
