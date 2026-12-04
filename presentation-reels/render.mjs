import {bundle} from '@remotion/bundler';
import {renderMedia, selectComposition, renderStill} from '@remotion/renderer';
import path from 'node:path';
const stills = process.argv.includes('--stills');
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts')});
const ids = process.argv.filter(a => a.startsWith('Reel'));
for (const id of ids.length ? ids : ['ReelDesert', 'ReelSpace', 'ReelRiyadh', 'ReelJeddah']) {
  const composition = await selectComposition({serveUrl, id});
  if (stills) {
    for (const fr of [50, 160, 230, 330, 420]) {
      await renderStill({composition, serveUrl, frame: fr, output: path.resolve('out', `${id}-${fr}.png`), chromiumOptions: {gl: 'swangle'}});
    }
  } else {
    await renderMedia({composition, serveUrl, codec: 'h264', crf: 18, outputLocation: path.resolve('out', `${id}.mp4`), chromiumOptions: {gl: 'swangle'}, concurrency: 4});
    console.log('done', id);
  }
}
