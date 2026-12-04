import React from 'react';
import {Composition} from 'remotion';
import {Reel} from './Reel';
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
  </>
);
