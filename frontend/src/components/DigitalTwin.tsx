"use client";

import React, { useRef, useState, useEffect } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import { OrbitControls, Box, Cylinder } from '@react-three/drei';
import * as THREE from 'three';

interface Robot {
  id: string;
  x: number;
  y: number;
  theta: number;
  status: string;
  battery: number;
}

const RobotMesh = ({ robot }: { robot: Robot }) => {
  const meshRef = useRef<THREE.Mesh>(null);
  const targetPos = useRef(new THREE.Vector3(robot.x, 0.5, robot.y));
  const currentPos = useRef(new THREE.Vector3(robot.x, 0.5, robot.y));
  
  // Update target when prop changes
  useEffect(() => {
    targetPos.current.set(robot.x, 0.5, robot.y);
  }, [robot.x, robot.y]);

  useFrame((state, delta) => {
    if (meshRef.current) {
      // Interpolate position for 60fps smoothness
      currentPos.current.lerp(targetPos.current, 0.1);
      meshRef.current.position.copy(currentPos.current);
      // Rotation could be interpolated too, simplified here
      meshRef.current.rotation.y = -robot.theta;
    }
  });

  const color = robot.status === 'ERROR' ? 'red' : robot.status === 'CHARGING' ? 'blue' : 'green';

  return (
    <Box ref={meshRef} args={[1, 1, 1]} castShadow>
      <meshStandardMaterial color={color} />
    </Box>
  );
};

const Warehouse = () => {
    // Simplified procedural warehouse visual
    return (
        <group>
            {/* Floor */}
            <mesh receiveShadow rotation={[-Math.PI / 2, 0, 0]} position={[100, 0, 100]}>
                <planeGeometry args={[200, 200]} />
                <meshStandardMaterial color="#cccccc" />
            </mesh>
            
            {/* Racks Dummy */}
            <Box args={[6, 5, 10]} position={[20, 2.5, 20]} castShadow>
                <meshStandardMaterial color="#888888" />
            </Box>
        </group>
    );
}

export default function DigitalTwin({ robots }: { robots: Record<string, Robot> }) {
  return (
    <div className="w-full h-full bg-slate-900 rounded-lg overflow-hidden">
      <Canvas shadows camera={{ position: [100, 100, 150], fov: 45 }}>
        <ambientLight intensity={0.5} />
        <directionalLight position={[10, 20, 10]} intensity={1} castShadow />
        <Warehouse />
        {Object.values(robots).map(r => (
          <RobotMesh key={r.id} robot={r} />
        ))}
        <OrbitControls target={[100, 0, 100]} />
      </Canvas>
    </div>
  );
}
