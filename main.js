const { app, BrowserWindow, shell } = require('electron');
const path = require('path');

function createWindow() {
  const win = new BrowserWindow({
    width: 1100,
    height: 750,
    minWidth: 800,
    minHeight: 600,
    title: 'Antrian Layanan SPMB - SMKN 1 Purwoasri',
    icon: path.join(__dirname, 'icon.ico'),
    autoHideMenuBar: true,
    webPreferences: {
      nodeIntegration: false,
      contextIsolation: true
    }
  });

  win.loadURL('https://jamils80.github.io/spmb-smeksapur/');

  // Buka tautan eksternal di browser default jika ada
  win.webContents.setWindowOpenHandler(({ url }) => {
    if (!url.startsWith('https://jamils80.github.io/spmb-smeksapur')) {
      shell.openExternal(url);
      return { action: 'deny' };
    }
    return { action: 'allow' };
  });
}

app.whenReady().then(createWindow);

app.on('window-all-closed', () => {
  if (process.platform !== 'darwin') app.quit();
});
