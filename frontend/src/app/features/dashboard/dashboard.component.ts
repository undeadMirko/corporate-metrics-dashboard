import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { HttpClientModule, HttpClient, HttpHeaders } from '@angular/common/http';
import { AuthService } from '../../core/services/auth.service';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule, HttpClientModule],
  template: `
    <div class="dashboard-container">
      <header class="header">
        <h1>Cloud Metrics Dashboard</h1>
        <button (click)="logout()" class="btn-logout">Logout</button>
      </header>
      
      <main class="content">
        <div class="metrics-grid">
          <div *ngFor="let metric of metrics" class="card">
            <h3>{{ metric.name }}</h3>
            <p class="value">{{ metric.value | number }} {{ metric.currency || '' }}</p>
            <div class="meta">
              <span>Category: {{ metric.category }}</span>
              <span>Region: {{ metric.region }}</span>
            </div>
          </div>
          <div *ngIf="metrics.length === 0" class="empty-state">
            No metrics available for your role/filters.
          </div>
        </div>
      </main>
    </div>
  `,
  styles: [`
    .dashboard-container { font-family: 'Inter', sans-serif; background: #0f172a; color: white; min-height: 100vh; padding: 2rem; }
    .header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 2rem; border-bottom: 1px solid #1e293b; padding-bottom: 1rem; }
    .btn-logout { background: #ef4444; color: white; border: none; padding: 0.5rem 1rem; border-radius: 4px; cursor: pointer; transition: background 0.3s; }
    .btn-logout:hover { background: #dc2626; }
    .metrics-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 1.5rem; }
    .card { background: #1e293b; padding: 1.5rem; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); border: 1px solid #334155; transition: transform 0.2s; }
    .card:hover { transform: translateY(-4px); border-color: #3b82f6; }
    .card h3 { margin: 0 0 1rem 0; color: #94a3b8; font-size: 1rem; font-weight: 500; }
    .value { font-size: 2rem; font-weight: 700; color: #f8fafc; margin: 0 0 1rem 0; }
    .meta { display: flex; justify-content: space-between; font-size: 0.875rem; color: #64748b; }
    .empty-state { grid-column: 1 / -1; text-align: center; padding: 3rem; color: #64748b; background: #1e293b; border-radius: 8px; border: 1px dashed #334155; }
  `]
})
export class DashboardComponent implements OnInit {
  metrics: any[] = [];

  constructor(private http: HttpClient, private authService: AuthService) {}

  ngOnInit(): void {
    this.fetchMetrics();
  }

  fetchMetrics(): void {
    const headers = new HttpHeaders({
      'Authorization': `Bearer ${this.authService.token}`
    });
    
    // In a real app this URL would be dynamic based on environment
    this.http.get<any[]>('http://localhost:8000/api/dashboard/metrics/', { headers }).subscribe({
      next: (data) => this.metrics = data,
      error: (err) => console.error('Failed to fetch metrics', err)
    });
  }

  logout(): void {
    this.authService.logout();
  }
}
