document.addEventListener('DOMContentLoaded', () => {

  const form = document.getElementById('signupForm');
  if (!form) return;

  // Password fields
  const pwd1 = form.querySelector('input[name="password1"]');
  const pwd2 = form.querySelector('input[name="password2"]');

  function showError(field, message) {
      const feedback = field.parentNode.querySelector('.invalid-feedback');
      feedback.textContent = message;
      field.classList.add('is-invalid');
  }

  function clearError(field) {
      const feedback = field.parentNode.querySelector('.invalid-feedback');
      feedback.textContent = '';
      field.classList.remove('is-invalid');
  }

  // Password match validation
  if (pwd1 && pwd2) {
      const help = document.createElement('div');
      help.classList.add('form-text', 'mt-1');
      pwd2.parentNode.appendChild(help);

      function checkPasswords() {
          const val1 = pwd1.value.trim();
          const val2 = pwd2.value.trim();

          if (val1 && val2) {
              if (val1 !== val2) {
                  help.textContent = 'Passwords do not match';
                  help.classList.remove('text-success');
                  help.classList.add('text-danger');
                  return false;
              } else {
                  help.textContent = 'Passwords match';
                  help.classList.remove('text-danger');
                  help.classList.add('text-success');
                  return true;
              }
          }
          help.textContent = '';
          return true;
      }

      pwd1.addEventListener('input', checkPasswords);
      pwd2.addEventListener('input', checkPasswords);
  }

  // Form submission validation
  form.addEventListener('submit', e => {
      let valid = true;

      // Required fields
      form.querySelectorAll('input, select').forEach(field => {
          if (field.hasAttribute('required') && !field.value.trim()) {
              showError(field, 'This field is required');
              valid = false;
          } else {
              clearError(field);
          }
      });

      // Password match check
      if (pwd1 && pwd2 && pwd1.value !== pwd2.value) {
          showError(pwd2, 'Passwords must match');
          valid = false;
      }

      if (!valid) e.preventDefault(); // prevent submission if invalid
  });

});
