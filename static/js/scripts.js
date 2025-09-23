document.addEventListener('DOMContentLoaded', () => {

  /* ----------------------------
     Password Match Validation
  ---------------------------- */
  const pwd1 = document.querySelector('input[name="password1"]');
  const pwd2 = document.querySelector('input[name="password2"]');
  const submit = document.querySelector('button[type="submit"]');

  if (pwd1 && pwd2 && submit) {
      // Create helper element under second password field
      const help = document.createElement('div');
      help.classList.add('form-text', 'mt-1');
      pwd2.parentNode.appendChild(help);

      function checkPasswords() {
          const val1 = pwd1.value.trim();
          const val2 = pwd2.value.trim();

          if (!val1 && !val2) {
              help.textContent = '';
              submit.disabled = false;
              return;
          }

          if (val1 !== val2) {
              help.textContent = 'Passwords do not match';
              help.classList.remove('text-success');
              help.classList.add('text-danger');
              submit.disabled = true;
          } else {
              help.textContent = 'Passwords match';
              help.classList.remove('text-danger');
              help.classList.add('text-success');
              submit.disabled = false;
          }
      }

      pwd1.addEventListener('input', checkPasswords);
      pwd2.addEventListener('input', checkPasswords);
      checkPasswords();
  }

  /* ----------------------------
     Required Field & Validation Highlighting
  ---------------------------- */
  const forms = document.querySelectorAll('form');
  forms.forEach(form => {
      form.addEventListener('submit', e => {
          let hasError = false;

          const requiredFields = form.querySelectorAll('[required]');
          requiredFields.forEach(field => {
              const errorId = field.name + "-error";
              let errorEl = document.getElementById(errorId);

              if (!field.value.trim()) {
                  hasError = true;

                  if (!errorEl) {
                      errorEl = document.createElement('div');
                      errorEl.id = errorId;
                      errorEl.classList.add('text-danger', 'small', 'mt-1');
                      field.parentNode.appendChild(errorEl);
                  }
                  errorEl.textContent = field.dataset.error || 'This field is required';
                  field.classList.add('is-invalid');
              } else {
                  if (errorEl) errorEl.remove();
                  field.classList.remove('is-invalid');
              }
          });

          if (hasError) e.preventDefault();
      });
  });

  /* ----------------------------
     Delete Confirmation for Person CRUD
  ---------------------------- */
  const deleteForms = document.querySelectorAll('.delete-form');
  deleteForms.forEach(f => {
      f.addEventListener('submit', e => {
          if (!confirm("Are you sure you want to delete this person?")) {
              e.preventDefault();
          }
      });
  });

  console.log("Custom JS loaded ✅");
});
