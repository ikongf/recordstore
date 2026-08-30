const targetAlbums = [
  {
    artist: 'Talking Heads',
    title: 'Remain in Light',
    year: 1980,
    front: '../data/covers/talking-heads-remain-in-light-front.jpg',
    back: '../data/covers/talking-heads-remain-in-light-back.jpg',
    tracks: [
      'Born Under Punches (The Heat Goes On)',
      'Crosseyed and Painless',
      'The Great Curve',
      'Once in a Lifetime',
      'Houses in Motion',
      'Seen and Not Seen',
      'Listening Wind',
      'The Overload',
    ],
  },
  {
    artist: 'Björk',
    title: 'Homogenic',
    year: 1997,
    front: '../data/covers/bjork-homogenic-front.jpg',
    back: '../data/covers/bjork-homogenic-back.jpg',
    tracks: [
      'Hunter',
      'Jóga',
      'Unravel',
      'Bachelorette',
      'All Neon Like',
      '5 Years',
      'Immature',
      'Alarm Call',
      'Pluto',
      'All Is Full of Love',
    ],
  },
  {
    artist: 'De La Soul',
    title: '3 Feet High and Rising',
    year: 1989,
    front: '../data/covers/de-la-soul-3-feet-high-and-rising-front.jpg',
    back: null,
    tracks: [
      'Intro',
      'The Magic Number',
      'Change in Speak',
      'Cool Breeze on the Rocks',
      'Can U Keep a Secret',
      'Jenifa Taught Me',
      'Eye Know',
      'Tread Water',
      'Potholes in My Lawn',
      'Say No Go',
      'Me Myself and I',
      'D.A.I.S.Y. Age',
    ],
  },
  {
    artist: 'Massive Attack',
    title: 'Mezzanine',
    year: 1998,
    front: '../data/covers/massive-attack-mezzanine-front.jpg',
    back: null,
    tracks: [
      'Angel',
      'Risingson',
      'Teardrop',
      'Inertia Creeps',
      'Exchange',
      'Dissolved Girl',
      'Man Next Door',
      'Black Milk',
      'Mezzanine',
      'Group Four',
    ],
  },
  {
    artist: 'LCD Soundsystem',
    title: 'Sound of Silver',
    year: 2007,
    front: '../data/covers/lcd-soundsystem-sound-of-silver-front.jpg',
    back: null,
    tracks: [
      'Get Innocuous!',
      'Time to Get Away',
      'North American Scum',
      'Someone Great',
      'All My Friends',
      'Us v Them',
      'Watch the Tapes',
      'Sound of Silver',
      'New York, I Love You',
    ],
  },
  {
    artist: 'Little Simz',
    title: 'Sometimes I Might Be Introvert',
    year: 2021,
    front: '../data/covers/little-simz-sometimes-i-might-be-introvert-front.jpg',
    back: null,
    tracks: [
      'Introvert',
      'Woman',
      'Two Worlds Apart',
      'I Love You, I Hate You',
      'Little Q, Pt. 1',
      'Little Q, Pt. 2',
      'Speed',
      'Standing Ovation',
      'I See You',
      'Rollin Stone',
      'Point and Kill',
      'Miss Understood',
    ],
  },
];

const bin = document.getElementById('bin');

async function initBin() {
  let records = targetAlbums;
  try {
    const res = await fetch('../data/bins.json');
    if (res.ok) {
      const data = await res.json();
      const bin01 = data?.aisles?.[0]?.shelves?.[0]?.bins?.[0];
      if (bin01?.records?.length) {
        records = bin01.records;
      }
    }
  } catch (err) {
    console.warn('Using fallback target albums:', err);
  }

  const items = records.map((record, index) => ({
    ...record,
    x: -160 + index * 64,
    y: (index % 2 === 0 ? -18 : 16) + (index % 3) * 4,
    rot: -12 + index * 4.4,
    scale: 1 - index * 0.015,
    z: records.length - index,
  }));

  bin.innerHTML = '';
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
    if (record.back) {
      back.style.backgroundImage = `url("${record.back}")`;
    } else {
      back.classList.add('record-side--liner');
      const trackItems = (record.tracks || [])
        .slice(0, 10)
        .map((t, idx) => `<li>${t}</li>`)
        .join('');
      back.innerHTML = `
        <div class="liner-header">
          <span class="liner-artist">${record.artist}</span>
          <span class="liner-title">${record.title} (${record.year || 'LP'})</span>
        </div>
        <ol class="liner-tracks">${trackItems}</ol>
        <div class="liner-footer">STEREO • 33⅓ RPM • VIRTUAL ARCHIVE</div>
      `;
    }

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
}

initBin();
