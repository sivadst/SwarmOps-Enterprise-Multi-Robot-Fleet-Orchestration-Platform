"use client";

import { useEffect, useState } from 'react';
import DigitalTwin from '@/components/DigitalTwin';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table';

export default function Dashboard() {
  const [robots, setRobots] = useState<Record<string, any>>({});
  
  useEffect(() => {
    // Fetch initial state
    fetch('http://localhost:8000/fleet/state')
      .then(res => res.json())
      .then(data => {
          if(!data.detail) {
              setRobots(data);
          }
      })
      .catch(console.error);

    // Connect to WebSocket for updates
    const ws = new WebSocket('ws://localhost:8000/ws');
    
    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      setRobots(data);
    };

    return () => ws.close();
  }, []);

  const robotList = Object.values(robots);
  const activeCount = robotList.filter(r => r.status === 'MOVING').length;
  const idleCount = robotList.filter(r => r.status === 'IDLE').length;

  return (
    <div className="min-h-screen bg-background p-6 flex flex-col gap-6">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold tracking-tight">SwarmOps Fleet Dashboard</h1>
        <div className="flex gap-4">
            <Card className="w-32">
                <CardHeader className="py-2"><CardTitle className="text-sm text-muted-foreground">Active Robots</CardTitle></CardHeader>
                <CardContent><p className="text-2xl font-bold">{activeCount}</p></CardContent>
            </Card>
            <Card className="w-32">
                <CardHeader className="py-2"><CardTitle className="text-sm text-muted-foreground">Idle Robots</CardTitle></CardHeader>
                <CardContent><p className="text-2xl font-bold">{idleCount}</p></CardContent>
            </Card>
            <Card className="w-32">
                <CardHeader className="py-2"><CardTitle className="text-sm text-muted-foreground">Total Fleet</CardTitle></CardHeader>
                <CardContent><p className="text-2xl font-bold">{robotList.length}</p></CardContent>
            </Card>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 h-[600px]">
        <div className="col-span-2">
            <Card className="h-full flex flex-col">
                <CardHeader>
                    <CardTitle>Live Digital Twin</CardTitle>
                </CardHeader>
                <CardContent className="flex-1 p-0 m-4 mt-0">
                    <DigitalTwin robots={robots} />
                </CardContent>
            </Card>
        </div>
        
        <div className="col-span-1">
            <Card className="h-full flex flex-col">
                <CardHeader>
                    <CardTitle>Fleet Telemetry</CardTitle>
                </CardHeader>
                <CardContent className="flex-1 overflow-auto">
                    <Table>
                        <TableHeader>
                            <TableRow>
                                <TableHead>ID</TableHead>
                                <TableHead>Status</TableHead>
                                <TableHead>Battery</TableHead>
                            </TableRow>
                        </TableHeader>
                        <TableBody>
                            {robotList.slice(0, 10).map((r) => (
                                <TableRow key={r.id}>
                                    <TableCell className="font-medium">{r.id}</TableCell>
                                    <TableCell>{r.status}</TableCell>
                                    <TableCell>{Math.round(r.battery)}%</TableCell>
                                </TableRow>
                            ))}
                        </TableBody>
                    </Table>
                </CardContent>
            </Card>
        </div>
      </div>
    </div>
  );
}
