import React from 'react';
import {Composition} from 'remotion';
import {Hook, HOOK_FRAMES} from './Hook';
import {Sample, SAMPLE_FRAMES} from './Sample';
import {Ep001Hook, EP1_HOOK_FRAMES} from './Ep001Hook';
import {Ep001Sec02, SEC02_FRAMES} from './Ep001Sec02';

export const Root: React.FC = () => (
  <>
    <Composition id="Hook" component={Hook} durationInFrames={HOOK_FRAMES} fps={30} width={1920} height={1080} />
    <Composition id="Sample" component={Sample} durationInFrames={SAMPLE_FRAMES} fps={30} width={1920} height={1080} />
    <Composition id="Ep001Hook" component={Ep001Hook} durationInFrames={EP1_HOOK_FRAMES} fps={30} width={1920} height={1080} />
    <Composition id="Ep001Sec02" component={Ep001Sec02} durationInFrames={SEC02_FRAMES} fps={30} width={1920} height={1080} />
  </>
);
