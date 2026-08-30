const records = [
  {
    artist: 'Talking Heads',
    title: 'Remain in Light',
    cover: 'https://coverartarchive.org/release/f57dbbd3-93b8-487a-a596-761bf838a498/40759646757.jpg',
  },
  {
    artist: 'Björk',
    title: 'Homogenic',
    cover: 'https://coverartarchive.org/release/7a2ad97a-55e9-48a4-953b-45ddc10f7f0f/44135822976.png',
  },
  {
    artist: 'De La Soul',
    title: '3 Feet High and Rising',
    cover: 'http://coverartarchive.org/release/08ffad75-2c74-3825-bbee-22a8ae1ae0b1/6491572553.jpg',
  },
  {
    artist: 'Massive Attack',
    title: 'Mezzanine',
    cover: 'https://coverartarchive.org/release/0d33ef7a-1f5d-4365-b807-b412271b99c3/45569529919.png',
  },
  {
    artist: 'LCD Soundsystem',
    title: 'Sound of Silver',
    cover: 'http://coverartarchive.org/release/76a05bcd-9a8b-4c38-9110-f6d7d8bd67fe/35811156024.jpg',
  },
  {
    artist: 'Little Simz',
    title: 'Sometimes I Might Be Introvert',
    cover: 'https://coverartarchive.org/release/b42c9e2d-01b7-4d06-82a8-461d6033b71b/30522672587.jpg',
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

items.forEach((record) => {
  const sleeve = document.createElement('article');
  sleeve.className = 'record-sleeve';
  sleeve.style.setProperty('--x', `${record.x}px`);
  sleeve.style.setProperty('--y', `${record.y}px`);
  sleeve.style.setProperty('--rot', `${record.rot}deg`);
  sleeve.style.setProperty('--scale', `${record.scale}`);
  sleeve.style.setProperty('--z', `${record.z}`);

  const cover = document.createElement('div');
  cover.className = 'record-cover';
  cover.style.backgroundImage = `url("${record.cover}")`;
  cover.style.backgroundSize = 'cover';
  cover.style.backgroundPosition = 'center';

  const label = document.createElement('div');
  label.className = 'record-label';
  label.innerHTML = `
    <strong>${record.artist}</strong>
    <span>${record.title}</span>
  `;

  sleeve.appendChild(cover);
  sleeve.appendChild(label);
  bin.appendChild(sleeve);
});
