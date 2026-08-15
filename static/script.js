document.addEventListener('DOMContentLoaded', function () {
  var quizForm = document.querySelector('form');
  if (quizForm) {
    quizForm.addEventListener('submit', function (event) {
      if (!confirm('Submit your quiz and view results?')) {
        event.preventDefault();
      }
    });
  }
});
