(() => {
  'use strict';
  // These are three recorded PC verification cases, not a live match calculator.
  const cases = {
    unbalanced: {
      a: '33.33', b: '100', aWidth: 100 / 3, bWidth: 100, lowA: true,
      harmonic: '약 50', accepted: false,
      reason: '한 방향이 50점 미만이므로, 조화평균이 약 50이어도 매칭하지 않음.'
    },
    normal: {
      a: '100', b: '100', aWidth: 100, bWidth: 100, lowA: false,
      harmonic: '100', accepted: true,
      reason: '두 방향 점수·정보 충분도·필수 조건을 모두 충족한 정상 사례.'
    },
    unknown: {
      a: '계산 불가', b: '100', aWidth: 0, bWidth: 100, lowA: true,
      harmonic: '계산 불가', accepted: false,
      reason: '한 방향의 실제 응답이 없어 정보 충분도 0%. 상대 방향이 100이어도 매칭하지 않음.'
    }
  };
  const byId = id => document.getElementById(id);
  document.querySelectorAll('[data-case]').forEach(button => {
    button.addEventListener('click', () => {
      const item = cases[button.dataset.case];
      if (!item) return;
      document.querySelectorAll('[data-case]').forEach(control => control.setAttribute('aria-pressed', String(control === button)));
      byId('score-a').textContent = item.a;
      byId('score-b').textContent = item.b;
      byId('score-a-bar').style.width = `${item.aWidth}%`;
      byId('score-b-bar').style.width = `${item.bWidth}%`;
      byId('score-a-bar').classList.toggle('low', item.lowA);
      byId('harmonic-score').textContent = item.harmonic;
      byId('match-status').textContent = item.accepted ? '매칭 허용' : '미매칭';
      byId('match-status').classList.toggle('rejected', !item.accepted);
      byId('case-reason').textContent = item.reason;
    });
  });
  // Each row contains the actual paired, precomputed outputs of wishFit and wish_fit.
  const choices = [...document.querySelectorAll('input[name="frequency"]')];
  function displayChoice(choice) {
    const row = choice.closest('.answer-row');
    const level = Number(choice.value);
    const label = row.querySelector('.option-text span').firstChild.textContent.trim();
    const fromWeb = row.querySelector('.web-value').textContent;
    const fromPython = row.querySelector('.server-value').textContent;
    const distance = Math.max(3 - level, 0);
    byId('selected-frequency').textContent = `${label} (${level}단계)`;
    const result = document.createElement('b');
    result.textContent = fromWeb === fromPython ? `웹과 서버 모두 ${fromWeb}` : `웹 ${fromWeb} · 서버 ${fromPython}`;
    const note = ['허용 범위 안', '허용 범위보다 한 단계 낮음', '허용 범위보다 두 단계 낮음'][distance];
    byId('fit-explanation').replaceChildren(note + ' · ', result);
    byId('formula').textContent = `1 − 0.5 × ${distance} = ${fromWeb}`;
    choices.forEach(item => item.closest('.answer-row').classList.toggle('chosen', item === choice));
  }
  choices.forEach(item => {
    const row = item.closest('.answer-row');
    item.setAttribute('aria-label', `${row.querySelector('.option-text').textContent.trim()}, 웹 ${row.querySelector('.web-value').textContent}, 서버 ${row.querySelector('.server-value').textContent}`);
    item.addEventListener('change', () => { if (item.checked) displayChoice(item); });
  });
  if (choices.length) displayChoice(choices.find(item => item.checked) || choices[1]);
})();
