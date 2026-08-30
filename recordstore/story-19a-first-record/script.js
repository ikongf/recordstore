const flipContainer = document.getElementById('flip-container');
const recordCard = document.getElementById('record-card');
const recordArt = document.getElementById('record-art');
const albumArtist = document.getElementById('album-artist');
const albumTitle = document.getElementById('album-title');
const albumYear = document.getElementById('album-year');
const recordBackArt = document.getElementById('record-back-art');
const recordBackTracks = document.getElementById('record-back-tracks');

async function loadAlbum() {
  try {
    const response = await fetch('./albums.json');
    const data = await response.json();
    const album = data.albums[0];

    if (!album) {
      return;
    }

    recordArt.src = album.frontImage;
    recordArt.alt = `${album.artist} - ${album.title}`;
    albumArtist.textContent = album.artist;
    albumTitle.textContent = album.title;
    albumYear.textContent = String(album.year);
    recordCard.setAttribute('aria-label', `${album.artist} ${album.title}`);

    recordBackArt.src = album.backImage;
    recordBackArt.alt = `${album.artist} - ${album.title} (back cover)`;
    recordBackTracks.innerHTML = '';
    (album.tracks || []).forEach((track) => {
      const li = document.createElement('li');
      li.textContent = track;
      recordBackTracks.appendChild(li);
    });
  } catch (error) {
    console.error('Failed to load album data:', error);
    albumArtist.textContent = 'Album';
    albumTitle.textContent = 'Missing cover';
    albumYear.textContent = '—';
  }
}

let isFlipped = false;

flipContainer.addEventListener('click', () => {
  isFlipped = !isFlipped;
  flipContainer.classList.toggle('is-flipped', isFlipped);
  console.log('isFlipped:', isFlipped);
});

loadAlbum();
