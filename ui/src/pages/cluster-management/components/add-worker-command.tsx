import { addWorkerGuide } from '@/pages/resources/config';
import { HighlightCode } from '@gpustack/core-ui';
import React from 'react';

type ViewModalProps = {
  currentGPU?: string;
  workerIP?: string;
  modelDir?: string;
  cacheDir?: string;
  containerName?: string;
  l2mManageDataVolume?: string;
  advertisAddress?: string;
  dtkVersion?: string;
  kvTransferIfname?: string;
  registrationInfo: {
    token: string;
    image: string;
    server_url: string;
    [key: string]: any;
  };
};

const AddWorkerCommand: React.FC<ViewModalProps> = ({
  registrationInfo,
  advertisAddress,
  workerIP,
  modelDir,
  cacheDir,
  currentGPU,
  containerName,
  l2mManageDataVolume,
  dtkVersion,
  kvTransferIfname
}) => {
  const code = React.useMemo(() => {
    const commandCode = addWorkerGuide['all'];
    return commandCode
      ?.registerWorker({
        registrationInfo,
        gpu: currentGPU || '',
        server: registrationInfo.server_url || origin,
        tag: '',
        advertisAddress: advertisAddress,
        workerIP: workerIP,
        modelDir: modelDir,
        cacheDir: cacheDir,
        containerName: containerName,
        l2mManageDataVolume: l2mManageDataVolume,
        dtkVersion: dtkVersion,
        kvTransferIfname,
        image: registrationInfo.image,
        token: registrationInfo.token || '${token}'
      })
      ?.trim()
      .replace(/\s+$/gm, '')
      .replace(/\\+$/, '');
  }, [
    registrationInfo,
    currentGPU,
    workerIP,
    modelDir,
    cacheDir,
    containerName,
    l2mManageDataVolume,
    advertisAddress,
    dtkVersion,
    kvTransferIfname
  ]);

  return (
    <HighlightCode
      theme="dark"
      code={code}
      copyValue={code}
      lang="bash"
      xScrollable={true}
    ></HighlightCode>
  );
};

export default AddWorkerCommand;

/* Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. */
