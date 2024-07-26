// JavaScript para manipular a visibilidade dos formulários
document.addEventListener("DOMContentLoaded", function() {
    {% if 'codigo_enviado' in session %}
      document.getElementById('codigo-form').style.display = 'block';
      document.getElementById('email-form').style.display = 'none';
    {% elif 'alterando_senha' in session %}
      document.getElementById('nova-senha-form').style.display = 'block';
      document.getElementById('codigo-form').style.display = 'none';
    {% endif %}
  });