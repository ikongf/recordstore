const records = [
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
];

const bin = document.getElementById('bin');

const items = records.map((record, index) => ({
  ...record,
  x: -150 + index * 52,
  y: (index % 2 === 0 ? -20 : 18) + (index % 3) * 4,
  rot: -12 + index * 4.2,
  scale: 1 - index * 0.02,
  z: records.length - index,
}));

let activeSleeve = null;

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

  const front = document.createElement('div');
  front.className = 'record-side record-side--front';
  front.style.backgroundImage = `url("${record.front}")`;

  const back = document.createElement('div');
  back.className = 'record-side record-side--back';
  back.style.backgroundImage = `url("${record.back}")`;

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
      } else {
        sleeve.classList.remove('is-pulled', 'is-flipped');
        activeSleeve = null;
        sleeve.title = 'Click to pull sleeve forward';
      }
    } else {
      if (activeSleeve) {
        activeSleeve.classList.remove('is-pulled', 'is-flipped');
        activeSleeve.title = 'Click to pull sleeve forward';
      }
      sleeve.classList.add('is-pulled');
      activeSleeve = sleeve;
      sleeve.title = 'Click to flip and inspect back cover';
    }
  });

  bin.appendChild(sleeve);
});

document.addEventListener('click', () => {
  if (activeSleeve) {
    activeSleeve.classList.remove('is-pulled', 'is-flipped');
    activeSleeve.title = 'Click to pull sleeve forward';
    activeSleeve = null;
  }
});
