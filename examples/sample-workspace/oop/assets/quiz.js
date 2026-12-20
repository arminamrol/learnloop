// learnloop quiz widget. Markup:
// <div class="quiz" data-answer="b">
//   <p class="q">Question</p>
//   <button data-choice="a">...</button> <button data-choice="b">...</button>
//   <p class="explain" hidden>Why b is right.</p>
// </div>
document.querySelectorAll(".quiz").forEach((quiz) => {
  const answer = quiz.dataset.answer;
  const explain = quiz.querySelector(".explain");
  quiz.querySelectorAll("button[data-choice]").forEach((button) => {
    button.addEventListener("click", () => {
      if (quiz.dataset.done) return;
      quiz.dataset.done = "1";
      quiz.querySelectorAll("button[data-choice]").forEach((b) => {
        if (b.dataset.choice === answer) b.classList.add("correct");
      });
      if (button.dataset.choice !== answer) button.classList.add("wrong");
      if (explain) explain.hidden = false;
    });
  });
});
