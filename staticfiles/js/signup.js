document.addEventListener('DOMContentLoaded', () => {

  const form = document.getElementById('signupForm');
  const pwd1 = document.querySelector('input[name="password1"]');
  const pwd2 = document.querySelector('input[name="password2"]');
  const submit = form.querySelector('button[type="submit"]');

  // ----------------------------
  // Password Match Validation
  // ----------------------------
  const pwdHelp = document.createElement('div');
  pwdHelp.classList.add('form-text', 'mt-1');
  pwd2.parentNode.appendChild(pwdHelp);

  function validatePasswordsMatch() {
    const val1 = pwd1.value.trim();
    const val2 = pwd2.value.trim();

    if (val1 === '' && val2 === '') {
      pwdHelp.textContent = '';
      return true;
    }

    if (val1 !== val2) {
      pwdHelp.textContent = 'Passwords do not match';
      pwdHelp.classList.remove('text-success');
      pwdHelp.classList.add('text-danger');
      return false;
    } else {
      pwdHelp.textContent = 'Passwords match';
      pwdHelp.classList.remove('text-danger');
      pwdHelp.classList.add('text-success');
      return true;
    }
  }

  pwd1.addEventListener('input', validatePasswordsMatch);
  pwd2.addEventListener('input', validatePasswordsMatch);

  // ----------------------------
  // Required Field Validation
  // ----------------------------
  function validateField(field) {
    const parentDiv = field.parentNode;
    const feedback = parentDiv.querySelector('.invalid-feedback');

    if (field.hasAttribute('required') && field.value.trim() === '') {
      field.classList.add('is-invalid');
      if (feedback) feedback.textContent = `${field.name.replace('_',' ')} is required`;
      return false;
    } else {
      field.classList.remove('is-invalid');
      if (feedback) feedback.textContent = '';
      return true;
    }
  }

  // ----------------------------
  // Form Submit Handler
  // ----------------------------
  form.addEventListener('submit', e => {
    let valid = true;

    form.querySelectorAll('input, select').forEach(field => {
      if (!validateField(field)) valid = false;
    });

    if (!validatePasswordsMatch()) valid = false;

    if (!valid) {
      e.preventDefault(); // Only prevent if invalid
    }
    // If valid, allow Django form submission
  });

  console.log("Signup JS loaded ✅");
});
