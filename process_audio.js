const fs = require('fs');
const path = require('path');
const cp = require('child_process');

const downloads = path.join(process.env.USERPROFILE, 'Downloads');
const fileName = 'Avicii, Alan Walker, Dua Lipa, Lost Frequencies & Kygo, The Chainsmokers Style - Summer Vibes #84 - Dan Nigro Deep.mp3';
const inputPath = path.join(downloads, fileName);
const outputPath = path.join(downloads, 'Summer_Vibes_2min.mp3');

console.log('Iniciando corte para 2 minutos...');

// Usar -ss 0 -t 120 garantindo o corte exato de 2 minutos
const cmd = `ffmpeg -y -i "${inputPath}" -ss 0 -t 120 -c:a libmp3lame -b:a 192k "${outputPath}"`;
console.log('Executando:', cmd);

try {
    cp.execSync(cmd, { stdio: 'inherit' });
    console.log('Sucesso! Arquivo salvo em:', outputPath);
} catch (err) {
    console.error('Erro ao executar ffmpeg:', err);
}
