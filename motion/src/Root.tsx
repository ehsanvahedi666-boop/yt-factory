import React from 'react';
import {Composition} from 'remotion';
import {Hook, HOOK_FRAMES} from './Hook';
import {Sample, SAMPLE_FRAMES} from './Sample';

export const Root: React.FC = () => (
  <>
    <Composition id="Hook" component={Hook} durationInFrames={HOOK_FRAMES} fps={30} width={1920} height={1080} />
    <Composition id="Sample" component={Sample} durationInFrames={SAMPLE_FRAMES} fps={30} width={1920} height={1080} />
  </>
);
