document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('signupForm');
    const pwd1 = document.querySelector('input[name="password1"]');
    const pwd2 = document.querySelector('input[name="password2"]');
    const submit = document.querySelector('button[type="submit"]');

    // Create helper element for password match & requirements
    const help = document.createElement('div');
    help.classList.add('form-text', 'mt-1');
    pwd2.parentNode.appendChild(help);

    function checkPassword() {
        const val1 = pwd1.value.trim();
        const val2 = pwd2.value.trim();
        let messages = [];

        if (val1.length < 8) messages.push("Password must be at least 8 characters.");
        if (/^\d+$/.test(val1)) messages.push("Password cannot be entirely numeric.");
        // Optionally, add more rules like common passwords

        if (val1 && val2 && val1 !== val2) messages.push("Passwords do not match.");

        if (messages.length) {
            help.innerHTML = messages.join("<br>");
            help.classList.remove('text-success');
            help.classList.add('text-danger');
            submit.disabled = true;
        } else if (val1 && val2 && val1 === val2) {
            help.textContent = "Passwords match";
            help.classList.remove('text-danger');
            help.classList.add('text-success');
            submit.disabled = false;
        } else {
            help.textContent = "";
            submit.disabled = false;
        }
    }

    pwd1.addEventListener('input', checkPassword);
    pwd2.addEventListener('input', checkPassword);

    // Highlight required fields before submitting
    form.addEventListener('submit', (e) => {
        let valid = true;
        form.querySelectorAll('[required]').forEach(field => {
            const errorDiv = field.nextElementSibling;
            if (!field.value.trim()) {
                field.classList.add('is-invalid');
                if (errorDiv) errorDiv.textContent = "This field is required";
                valid = false;
            } else {
                field.classList.remove('is-invalid');
                if (errorDiv) errorDiv.textContent = "";
            }
        });

        checkPassword(); // check password before submit
        if (!valid || submit.disabled) e.preventDefault();
    });
});
