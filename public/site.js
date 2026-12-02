// Estate Legacy LLC — menu toggle and inquiry form.
(function () {
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.textContent = open ? 'Close' : 'Menu';
    });
  }

  // If the contact email was not filled in when the site was built, hide email-only items.
  var forms = document.querySelectorAll('.inquiry-form');
  var email = forms.length ? forms[0].getAttribute('data-email') : '';
  var hasEmail = email && email.indexOf('@') > 0 && email.indexOf('__') === -1;
  if (!hasEmail) {
    document.querySelectorAll('.email-only').forEach(function (el) { el.hidden = true; });
  }

  // Open the inquiry form with the matching topic when a page link asks for one (e.g. /contact/?topic=sell).
  var params = new URLSearchParams(location.search);

  forms.forEach(function (form) {
    var topic = params.get('topic');
    if (topic && form.elements.topic.querySelector('option[value="' + topic + '"]')) form.elements.topic.value = topic;

    var note = form.querySelector('.form-note');
    var btn = form.querySelector('button[type=submit]');
    if (!hasEmail) {
      note.textContent = 'Online requests are being set up. Please call ' + form.getAttribute('data-phone') + ' in the meantime.';
      btn.disabled = true;
      btn.style.opacity = '.5';
    }

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var err = form.querySelector('.form-error');
      var done = form.querySelector('.form-done');
      err.hidden = true;
      var name = form.elements.name.value.trim();
      var phone = form.elements.phone.value.trim();
      var mail = form.elements.email.value.trim();
      if (!name) { err.textContent = 'Add your name so we know who to reply to.'; err.hidden = false; form.elements.name.focus(); return; }
      if (!phone && !mail) { err.textContent = 'Add a phone number or email so we can reach you.'; err.hidden = false; form.elements.phone.focus(); return; }

      var topicText = form.elements.topic.options[form.elements.topic.selectedIndex].text;
      var lines = ['Name: ' + name];
      if (phone) lines.push('Phone: ' + phone);
      if (mail) lines.push('Email: ' + mail);
      lines.push('Looking for help with: ' + topicText);
      ['area', 'budget', 'dates'].forEach(function (k) {
        if (form.elements[k] && form.elements[k].value.trim()) {
          var label = { area: 'Property or area', budget: 'Price range', dates: 'Dates' }[k];
          lines.push(label + ': ' + form.elements[k].value.trim());
        }
      });
      var services = Array.prototype.slice.call(form.querySelectorAll('input[name=services]:checked')).map(function (c) { return c.value; });
      if (services.length) lines.push('Services wanted: ' + services.join(', '));
      if (form.elements.message.value.trim()) lines.push('', form.elements.message.value.trim());

      var subject = 'Website request: ' + topicText + ' (' + name + ')';
      location.href = 'mailto:' + email + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
      done.hidden = false;
    });
  });
})();
