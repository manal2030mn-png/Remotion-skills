import React from 'react';
import {Composition} from 'remotion';
import {Reel} from './Reel';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {OldDeck} from './OldDeck';
import {ProDeck, PRO_DURATION} from './ProDeck';
import {riyadhPro, jeddahPro} from './proThemes';
import {Theme} from './themes';
import {ProDeck2, PRO2_DURATION} from './ProDeck2';
import {riyadh2, jeddah2} from './pro2Themes';

const OldClip: React.FC<{theme: Theme}> = ({theme}) => {
  const f = useCurrentFrame();
  return <AbsoluteFill><OldDeck theme={theme} f={f} /></AbsoluteFill>;
};
import {desert, space, riyadh, jeddah} from './themes';

export const FPS = 30;
export const DURATION = 450; // 15s
export const SWITCH = 195; // cut from 1990 -> 2027

export const Root: React.FC = () => (
  <>
    <Composition id="ReelDesert" component={Reel} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} defaultProps={{theme: desert}} />
    <Composition id="ReelSpace" component={Reel} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} defaultProps={{theme: space}} />
    <Composition id="ReelRiyadh" component={Reel} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} defaultProps={{theme: riyadh}} />
    <Composition id="ReelJeddah" component={Reel} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} defaultProps={{theme: jeddah}} />
    <Composition id="OldRiyadh" component={OldClip} durationInFrames={SWITCH} fps={FPS} width={1920} height={1080} defaultProps={{theme: riyadh}} />
    <Composition id="OldJeddah" component={OldClip} durationInFrames={SWITCH} fps={FPS} width={1920} height={1080} defaultProps={{theme: jeddah}} />
    <Composition id="ProRiyadh" component={ProDeck} durationInFrames={PRO_DURATION} fps={FPS} width={1920} height={1080} defaultProps={{theme: riyadhPro}} />
    <Composition id="ProJeddah" component={ProDeck} durationInFrames={PRO_DURATION} fps={FPS} width={1920} height={1080} defaultProps={{theme: jeddahPro}} />
    <Composition id="Pro2Riyadh" component={ProDeck2} durationInFrames={PRO2_DURATION} fps={FPS} width={1920} height={1080} defaultProps={{theme: riyadh2}} />
    <Composition id="Pro2Jeddah" component={ProDeck2} durationInFrames={PRO2_DURATION} fps={FPS} width={1920} height={1080} defaultProps={{theme: jeddah2}} />
  </>
);
