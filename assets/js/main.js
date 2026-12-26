// Menu recolhível. Sem JavaScript, os links ficam sempre visíveis.
const botao = document.querySelector('.menu-botao');
const menu = document.querySelector('#menu');

function alternar(abrir) {
  menu.classList.toggle('aberto', abrir);
  botao.setAttribute('aria-expanded', String(abrir));
}

botao.addEventListener('click', () => alternar(botao.getAttribute('aria-expanded') !== 'true'));

menu.addEventListener('click', (evento) => {
  if (evento.target.closest('a')) alternar(false);
});

document.addEventListener('keydown', (evento) => {
  if (evento.key === 'Escape' && botao.getAttribute('aria-expanded') === 'true') {
    alternar(false);
    botao.focus();
  }
});
