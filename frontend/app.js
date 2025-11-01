document.getElementById('ask').onclick = async function(){
  const q = document.getElementById('q').value || 'Compare average annual rainfall in Maharashtra and Karnataka for the last 3 years';
  const res = await fetch('http://localhost:8000/ask', {
    method: 'POST',
    headers: {'Content-Type':'application/json'},
    body: JSON.stringify({question: q})
  });
  const j = await res.json();
  const out = document.getElementById('out');
  const div = document.createElement('div');
  div.className = 'msg';
  div.innerHTML = `<div class='q'><b>Q:</b> ${q}</div><div class='a'><b>A:</b><br>${j.answer.replace(/\n/g,'<br/>')}</div>`;
  if(j.citations && j.citations.length){
    const s = document.createElement('div');
    s.className='sources';
    s.innerHTML = '<b>Sources:</b><br/>' + j.citations.map(c=>`<div><a href="${c.url}" target="_blank">${c.title}</a></div>`).join('');
    div.appendChild(s);
  }
  out.prepend(div);
}
