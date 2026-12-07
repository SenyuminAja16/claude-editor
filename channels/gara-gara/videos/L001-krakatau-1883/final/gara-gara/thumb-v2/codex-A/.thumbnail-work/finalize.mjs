import { spawnSync } from 'node:child_process';
import { writeFileSync } from 'node:fs';

function ff(args, raw = false) {
  const r = spawnSync('ffmpeg', ['-hide_banner', '-loglevel', 'error', ...args], { maxBuffer: 64 * 1024 * 1024 });
  if (r.status !== 0) throw new Error(r.stderr.toString());
  return raw ? r.stdout : undefined;
}
const w = 1664, h = 936;
const boundary = 'if(lt(Y,280),790,if(lt(Y,360),790+(Y-280)*0.5625,if(lt(Y,420),835+(Y-360)*0.4166667,860+(Y-420)*1.5)))';
const mask = `min(1,max(0,(X-${boundary})/8))*min(1,max(0,(470-Y)/15))`;
const generated = '/home/ahmad-mafaza-afnani/.codex/generated_images/01a20655-24bb-7c03-94a2-1b831f907306/';
const inputs = ['exec-1fcfd9af-fe22-4dff-8c8f-d3161349bc8f.png', 'exec-02389fd9-6c7b-4c26-adb3-4389e95665d7.png'];
const source = ff(['-i', 'src-A.png', '-frames:v', '1', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], true);
const report = [];
for (let i = 0; i < inputs.length; i++) {
  const name = `A${i + 1}`;
  const native = `.thumbnail-work/${name}-native.png`;
  ff(['-y', '-i', 'src-A.png', '-i', generated + inputs[i], '-filter_complex', `[0:v]format=gbrp[base];[1:v]scale=${w}:${h}:flags=lanczos,format=gbrp[edit];[base][edit]blend=all_expr='A*(1-${mask})+B*${mask}',format=rgb24[out]`, '-map', '[out]', '-frames:v', '1', '-update', '1', native]);
  const composite = ff(['-i', native, '-frames:v', '1', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], true);
  let protectedDifferences = 0, warmForegroundDifferences = 0, changedPixels = 0;
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    const k = (y * w + x) * 3;
    const changed = source[k] !== composite[k] || source[k + 1] !== composite[k + 1] || source[k + 2] !== composite[k + 2];
    if (!changed) continue;
    changedPixels++;
    if (x <= 790 || y >= 470) protectedDifferences++;
    if (source[k] > source[k + 2]) warmForegroundDifferences++;
  }
  if (protectedDifferences || warmForegroundDifferences) throw new Error(`${name}: preserved illustration verification failed`);
  ff(['-y', '-i', native, '-vf', 'scale=3840:2160:flags=lanczos,format=rgb24', '-frames:v', '1', '-update', '1', `${name}.png`]);
  ff(['-y', '-i', `${name}.png`, '-vf', 'scale=320:180:flags=lanczos', '-frames:v', '1', '-update', '1', `.thumbnail-work/${name}-mobile.png`]);
  report.push({ file: `${name}.png`, size: '3840x2160', aspect: '16:9', nativeComposite: '1664x936', export: 'Lanczos upscale, no crop', changedPixels, protectedDifferences, warmForegroundDifferences });
}
writeFileSync('.thumbnail-work/verification.json', JSON.stringify(report, null, 2) + '\n');
console.log(JSON.stringify(report, null, 2));
