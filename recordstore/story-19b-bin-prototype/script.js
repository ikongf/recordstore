const fallbackVerifiedRecords = [
  {
    artist: 'Talking Heads',
    title: 'Remain in Light',
    front: '../data/covers/talking-heads-remain-in-light-front.jpg',
    back: '../data/covers/talking-heads-remain-in-light-back.jpg',
  },
  {
    artist: 'Björk',
    title: 'Homogenic',
    front: '../data/covers/bjork-homogenic-front.jpg',
    back: '../data/covers/bjork-homogenic-back.jpg',
  },
  {
    artist: 'Portishead',
    title: 'Dummy',
    front: '../data/covers/portishead-dummy-front.jpg',
    back: '../data/covers/portishead-dummy-back.jpg',
  },
  {
    artist: 'Kraftwerk',
    title: 'The Man-Machine',
    front: '../data/covers/kraftwerk-the-man-machine-front.jpg',
    back: '../data/covers/kraftwerk-the-man-machine-back.jpg',
  },
  {
    artist: 'Radiohead',
    title: 'Kid A',
    front: '../data/covers/radiohead-kid-a-front.jpg',
    back: '../data/covers/radiohead-kid-a-back.jpg',
  },
  {
    artist: 'Rosalía',
    title: 'El Mal Querer',
    front: '../data/covers/rosalia-el-mal-querer-front.jpg',
    back: '../data/covers/rosalia-el-mal-querer-back.jpg',
  },
  {
    artist: 'A Tribe Called Quest',
    title: 'Midnight Marauders',
    front: '../data/covers/a-tribe-called-quest-midnight-marauders-front.jpg',
    back: '../data/covers/a-tribe-called-quest-midnight-marauders-back.jpg',
  },
  {
    artist: 'The Roots',
    title: 'Things Fall Apart',
    front: '../data/covers/the-roots-things-fall-apart-front.jpg',
    back: '../data/covers/the-roots-things-fall-apart-back.jpg',
  },
  {
    artist: 'Miles Davis',
    title: 'Bitches Brew',
    front: '../data/covers/miles-davis-bitches-brew-front.jpg',
    back: '../data/covers/miles-davis-bitches-brew-back.jpg',
  },
  {
    artist: 'Sun Ra',
    title: 'Space Is the Place',
    front: '../data/covers/sun-ra-space-is-the-place-front.jpg',
    back: '../data/covers/sun-ra-space-is-the-place-back.jpg',
  },
  {
    artist: 'Bob Marley & The Wailers',
    title: 'Exodus',
    front: '../data/covers/bob-marley-the-wailers-exodus-front.jpg',
    back: '../data/covers/bob-marley-the-wailers-exodus-back.jpg',
  },
];

const bin = document.getElementById('bin');
const hintEl = document.getElementById('inspection-hint');

function setHint(text) {
  if (hintEl) {
    hintEl.textContent = text;
  }
}

async function initBin() {
  let records = fallbackVerifiedRecords;
  try {
    const res = await fetch('../data/bins.json');
    if (res.ok) {
      const data = await res.json();
      const binRecords = data?.aisles?.[0]?.shelves?.[0]?.bins?.[0]?.records;
      if (Array.isArray(binRecords) && binRecords.length > 0) {
        records = binRecords.filter((r) => r.front && r.back);
      }
    }
  } catch (err) {
    console.warn('Loading fallback verified records:', err);
  }

  const totalCount = records.length;
  const stepX = totalCount > 8 ? 44 : 54;
  const startX = -((totalCount - 1) * stepX) / 2;
  const rotStep = totalCount > 8 ? 2.1 : 4.4;
  const startRot = -((totalCount - 1) * rotStep) / 2;

  const items = records.map((record, index) => ({
    ...record,
    x: startX + index * stepX,
    y: (index % 2 === 0 ? -14 : 12) + (index % 3) * 3,
    rot: startRot + index * rotStep,
    scale: 1 - (index % 4) * 0.01,
    z: records.length - index,
  }));

  bin.innerHTML = '';
  let activeSleeve = null;

  function returnActiveToBin() {
    if (activeSleeve) {
      activeSleeve.classList.remove('is-pulled', 'is-flipped');
      activeSleeve.title = 'Click to pull sleeve forward';
      activeSleeve = null;
      bin.classList.remove('has-active-sleeve');
      setHint('Click a sleeve to pull forward in full scale • Click again to flip 3D back cover');
    }
  }

  items.forEach((record) => {
    const sleeve = document.createElement('button');
    sleeve.type = 'button';
    sleeve.className = 'record-sleeve';
    sleeve.style.setProperty('--x', `${record.x}px`);
    sleeve.style.setProperty('--y', `${record.y}px`);
    sleeve.style.setProperty('--rot', `${record.rot}deg`);
    sleeve.style.setProperty('--scale', `${record.scale}`);
    sleeve.style.setProperty('--z', `${record.z}`);
    sleeve.setAttribute('aria-label', `${record.artist} - ${record.title}`);
    sleeve.title = 'Click to pull sleeve forward';

    const front = document.createElement('div');
    front.className = 'record-side record-side--front';
    const frontImg = document.createElement('img');
    frontImg.className = 'record-art-img';
    frontImg.src = record.front_hd || record.front;
    frontImg.alt = `${record.artist} - ${record.title} front cover`;
    front.appendChild(frontImg);

    const back = document.createElement('div');
    back.className = 'record-side record-side--back';
    const backImg = document.createElement('img');
    backImg.className = 'record-art-img';
    backImg.src = record.back_hd || record.back;
    backImg.alt = `${record.artist} - ${record.title} back cover`;
    back.appendChild(backImg);

    const label = document.createElement('div');
    label.className = 'record-label';
    label.innerHTML = `
      <strong>${record.artist}</strong>
      <span>${record.title}</span>
    `;

    sleeve.appendChild(front);
    sleeve.appendChild(back);
    sleeve.appendChild(label);

    sleeve.addEventListener('click', (e) => {
      e.stopPropagation();

      if (activeSleeve === sleeve) {
        if (!sleeve.classList.contains('is-flipped')) {
          sleeve.classList.add('is-flipped');
          sleeve.title = 'Click to return sleeve to the bin';
          setHint(`Viewing back cover of "${record.title}" • Click again or click crate to return to bin`);
        } else {
          returnActiveToBin();
        }
      } else {
        if (activeSleeve) {
          activeSleeve.classList.remove('is-pulled', 'is-flipped');
          activeSleeve.title = 'Click to pull sleeve forward';
        }
        sleeve.classList.add('is-pulled');
        activeSleeve = sleeve;
        bin.classList.add('has-active-sleeve');
        sleeve.title = 'Click to flip and inspect back cover';
        setHint(`Inspecting "${record.artist} — ${record.title}" • Click record to flip to back cover • Esc to return`);
      }
    });

    bin.appendChild(sleeve);
  });

  document.addEventListener('click', (e) => {
    if (activeSleeve && !activeSleeve.contains(e.target)) {
      returnActiveToBin();
    }
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      returnActiveToBin();
    }
  });
}

initBin();


